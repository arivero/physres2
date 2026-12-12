"""Verify the offline review. Optionally compare public page captures and git objects.

--forum DIR accepts 485247-p1.html ... 551549-p12.html. Requires bs4.
--checkouts DIR reads pinned git objects under DIR and uses pdftotext.
--issues rechecks the four selected mutable issue citations via gh.
No comments or repository updates are issued.
"""
from argparse import ArgumentParser
from collections import Counter
import hashlib
import html
import json
from pathlib import Path
import re
import subprocess
import unicodedata
from urllib.parse import unquote, urlsplit

import render as r


def require(ok, message):
    if not ok:
        raise ValueError(message)


def counts():
    require(len(r.pages) == 24, "page count")
    require(len(r.posts) == len(r.post) == len({p["pid"] for p in r.posts}) == 262, "post IDs")
    require(len(r.refs) == len(r.reference) == 524, "reference keys")
    require(set(r.reference) == {f"R{i:03}" for i in range(1,525)}, "reference numbering")
    require(len(r.evidence) == len({(e["repository"],e["id"]) for e in r.evidence}) == 213,
            "unique source–repository pairs")
    require(set(r.cites) == set(r.reference), "uncited or unknown source")
    require(set(r.uses) <= set(r.post), "unknown post in mention file")
    require(len(r.repos) == 12, "repositories")
    for t, tid, last, expected, direct_total in [
            ("P","485247",356,165,312), ("K","551549",358,97,156)]:
        pages = [p for p in r.pages if p["thread"] == t]
        require([int(p["page"]) for p in pages] == list(range(1,13)), t+" page sequence")
        numbers = []
        group = []
        for page in pages:
            no = int(page["page"])
            first, final = int(page["first"]), int(page["last"])
            numbers += list(range(first, final+1))
            require(tid in page["url"], t+" URL")
            require(re.fullmatch(r"[a-f0-9]{64}",page["sha256"]), t+" digest")
            path = r.ROOT/r.SHELVES[t]/f"{no:02}.md"
            labels = re.findall(r"^### ([PK]\d+)$", path.read_text(), re.M)
            selected = page["author_posts"].split(",")
            require(labels == [t+x for x in selected], str(path))
            for n in selected:
                code = t+n
                p = r.post[code]
                require(first <= int(n) <= final and p["page"] == page["page"],code)
                require(p["url"].endswith("post-"+p["pid"]) and tid in p["url"],code)
                require(p["url"] in path.read_text(),code+" missing original")
                require(all(p[f] for f in p),code+" incomplete")
                require(all(k in r.actions for k in p["actions"].split(",")),code+" action")
                group.append(code)
        require(numbers == list(range(1,last+1)),t+" visible numbers")
        require(group == [k for k in r.post if k.startswith(t)] and len(group)==expected,
                t+" Porter numbers")
        require(sum(x["post"][0]==t and x["method"] in r.DIRECT for x in r.mentions)
                == direct_total,t+" direct mentions")
    direct = [m for m in r.mentions if m["method"] in r.DIRECT]
    require(len(direct)==468 and len({(m["post"],m["id"]) for m in direct})==467,
            "direct occurrence count")
    require({m["id"] for m in direct}=={n for n in r.reference if n<"R423"},
            "direct source range")
    require({m["post"] for m in direct if m["method"]=="attachment"}=={"P92","P94","P98"},
            "attachment posts")
    require(sum(m["method"]=="attachment" for m in direct)==4, "attachment count")
    require({m["locator"].split("00425")[-1] for m in direct if m["id"]=="R379"}=={"v1","v2"},
            "Koide editions")
    for n,ref in r.reference.items():
        repos = [x["repository"] for x in r.hits.get(n,())]
        require(",".join(repos)==ref["repositories"],n+" repository map")
        require((ref["status"]=="public")==bool(repos),n+" status")
        require(bool(ref["source"]) or ref["status"]=="unspecified",n+" missing URL")
        require(bool(ref["citation"].strip()),n+" missing description")
        page = r.ROOT/r.ref_path(n).split("#")[0]
        require(f"### {n}\n" in page.read_text(),n+" reference entry")
    require(Counter(x["status"] for x in r.refs if x["origin"]=="direct")
            == {"public":62, "local only":15, "index only":135, "no hit":210},
            "direct coverage")
    require(Counter(x["status"] for x in r.refs if x["origin"]=="additional")
            == {"public":43, "local only":7, "index only":1, "no hit":39,"unspecified":12},
            "additional coverage")
    for repo in r.repos:
        require(sum(x["repository"]==repo["repository"] for x in r.evidence)==int(repo["hits"]),
                repo["repository"])
    print("24 pages, 714 visible posts, 262 assessments, 524 sources and 213 matches verified")


def check_links():
    count = 0
    for p in r.ROOT.rglob("*.md"):
        for target in re.findall(r"\]\(([^)\s]+)\)",p.read_text()):
            if target.startswith(("https://","http://")):
                continue
            url = urlsplit(target)
            file = (p.parent/unquote(url.path)).resolve() if url.path else p
            require(file.is_file(),f"{p.name} -> {target}")
            if url.fragment and file.suffix == ".md":
                headings = re.findall(r"^#+ (.+)$",file.read_text(),re.M)
                anchors = {re.sub(r"[^\w -]","",h.lower()).replace(" ","-") for h in headings}
                require(unquote(url.fragment) in anchors, f"{p.name} -> {target} missing heading")
            count += 1
    print(count, "relative links and heading targets verified")


def forum(folder):
    from bs4 import BeautifulSoup
    changed = 0
    for pg in r.pages:
        n = "485247" if pg["thread"]=="P" else "551549"
        path = folder / (n+"-p"+pg["page"]+".html")
        raw = path.read_bytes()
        changed += (hashlib.sha256(raw).hexdigest()!=pg["sha256"])
        soup = BeautifulSoup(raw,"html.parser",from_encoding="utf-8")
        all_posts, porter = [], []
        for a in soup.select("article.message--post[data-content]"):
            label = a.select_one(".message-attribution").get_text(" ",strip=True)
            index = re.search(r"#(\d+)",label)[1]
            all_posts.append(int(index))
            ident = a.select_one(".username").get("data-user-id")
            if ident == "103130":
                code = pg["thread"] + index
                require(a["data-author"].casefold()=="mitchell porter",code+" author")
                require(a["data-content"]=="post-"+r.post[code]["pid"],code+" stable ID")
                require(a.select_one("a[data-print-url]")["data-print-url"]==r.post[code]["url"],
                        code+" permalink")
                porter.append(index)
        require(all_posts==list(range(int(pg["first"]),int(pg["last"])+1)),str(path))
        require(porter==pg["author_posts"].split(","),str(path)+" author list")
    print("Forum numbers and account IDs agree. Differing page digests",changed)


def norm(t):
    plain = unicodedata.normalize("NFKD",html.unescape(unquote(t))).casefold()
    plain = re.sub(r"\\(?:textit|textbf|emph|operatorname|mathrm|mathcal|text|url|it|bf)\b","",plain)
    return re.sub("[^a-z0-9]+","",plain)


def pinned(folder, issues):
    pins = {f["repository"]:f["commit"] for f in r.repos}
    done = 0
    paths = {}
    for e in r.evidence:
        repo,rel = e["repository"],e["path"]
        if e["kind"]=="issue":
            if not issues:
                continue
            result = subprocess.check_output(["gh","issue","view",rel.split("/")[-1],
                     "-R","arivero/"+repo,"--json","title,body,comments"])
            j = json.loads(result)
            text = "\n".join([j["title"],j["body"]]+[v["body"] for v in j["comments"]])
            require(e["url"]=="https://github.com/arivero/"+repo+"/"+rel,e["url"])
        else:
            if folder is None:
                continue
            leaf = {"physres2":"phys3","OpenAI-YM-20261028":"ym-release/OpenAI-YM-20261028"}
            path = folder/repo
            if not (path/".git").exists():
                path = folder/leaf.get(repo,repo)
            key = (repo,rel)
            expect = f"/arivero/{repo}/blob/{pins[repo]}/{rel}"
            require(unquote(urlsplit(e["url"]).path)==expect,e["url"])
            if key not in paths:
                buf = subprocess.check_output(["git","-C",str(path),"show",pins[repo]+":"+rel])
                if rel.lower().endswith(".pdf"):
                    buf = subprocess.check_output(["pdftotext","-layout","-","-"],input=buf)
                paths[key] = buf.decode("utf8","replace")
            text = paths[key]
        spot = e["location"]
        if spot.startswith("p. "):
            text = text.split("\f")[int(spot[3:])-1]
        elif spot.isnumeric() and e["kind"]!="issue":
            # Include wrapped title lines. The link jumps to the first one.
            text = "\n".join(text.split("\n")[int(spot)-1:int(spot)+12])
        require(e["token"] in norm(text) or e["token"] in norm(rel),
                f"{e['id']} {repo} {rel} {spot}")
        done+=1
    print(done,"matched work markers verified against their recorded locations")


if __name__ == "__main__":
    cli = ArgumentParser(description=__doc__)
    cli.add_argument("--forum",type=Path)
    cli.add_argument("--checkouts",type=Path)
    cli.add_argument("--issues",action="store_true")
    args = cli.parse_args()
    counts()
    check_links()
    if args.forum:
        forum(args.forum)
    if args.checkouts or args.issues:
        pinned(args.checkouts,args.issues)
