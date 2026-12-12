"""Build the review pages and an offline-capable browser from the reviewed TSVs."""
from collections import defaultdict, Counter
import csv
import html
import json
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parent
SITE = ROOT.parents[1]/"docs"/"porter"
TREE = "https://github.com/arivero/physres2/blob/main/results/porter-review/"
SITE_URL = "https://arivero.github.io/physres2/porter/"
SHELVES = {"P": "pairing", "K": "koide"}
NAMES = {"P": "Pairing", "K": "Koide"}
DIRECT = {"anchor", "attachment", "printed", "identifier"}
LABELS = {
    "public": "Public match", "local only": "Local study only",
    "index only": "Earlier index only", "no hit": "No match in scope",
    "unspecified": "No unique publication"
}
ACCESS = {
    "metadata": "Bibliographic record",
    "selected PDF": "Selected PDF passages",
    "indexed": "Web page identified",
    "limited": "Limited access",
    "anchor": "Linked",
    "alternate": "Read via another copy",
    "linked": "Link carried forward",
    "scan": "Handwritten sheet inspected",
    "unnamed": "Named topic"
}
INTRO = {
    "P": [
        ("What is being paired", "Two separate maps enter the discussion. Replacing a constituent changes baryon number. Replacing a complete meson by a lepton need not do so. The first test is the pole content of the proposed sources."),
        ("Which component interpolates the pion", "The early SQCD proposal identifies a quark bilinear in the highest component of a chiral product. That makes its propagating pole and normalization the next calculation. A formal superfield alone leaves them open."),
        ("Colour, strings and the top lifetime", "Check centre charge before adding constituents. For a surviving operator, the length dependence of its lowest excitation separates an endpoint proposal from a massless interior mode."),
        ("Four handwritten weak-weight sheets", "The scan reconstruction changes one multiplicity from six to twelve per sign. Two projections of the same starting labels can be distinguished through inclusive weak-current strengths."),
        ("The exotic spinor and the missing flavour", "A charge-four-thirds diquark has no ordinary quark of the same charge. This page puts the missing fermion at the centre of the problem. A proposed microscopic alternative also has to survive flavour decoupling."),
        ("From a chiral condensate to a mass scale", "The largest risk is importing a free weak or family coefficient into a claimed strong-scale prediction. Mixed-charge amplitudes and the geometry of the proposed brane endpoints give separate tests."),
        ("Which numerical inputs were used", "The comparison of two editions of the scalar estimate at P201 is a useful control. The scale change affects the number being compared. Neither mass fitting nor a current-current analogy determines the dynamics."),
        ("A concrete supersymmetric meson", "P222–223 recover a worked field-theory example. A generalization gives three lepton families in five rows, subject to changed constituent charges. A canonical inverse Yukawa vertex remains to be established."),
        ("Flavour, gauge and vortex charges", "A successful electric branching can still give the wrong weak representation. The charged-vortex proposal passes one integer test in a particular vacuum, which leaves a distinct question about physical defect modes."),
        ("From the string to the two strange channels", "P298 identifies two different assignments of the same endpoint. A normalized decuplet current gives a sharp bound on their selectivity. This page also separates a worldsheet algebra from four-dimensional anomaly matching."),
        ("A dual description without double counting", "P303 distinguishes the field in the original theory from the physical state. Several later proposals have a short representation test before a dynamical calculation is warranted."),
        ("Composite families and observable responses", "The preon truncation fails to supply the chiral leptons. In a finite-chain application of the mass-response idea, equal energies and slopes can coexist with poor local transfer. The top threshold is a different timescale problem.")
    ],
    "K": [
        ("From six masses to a flavon potential", "The opening comparison has three independent parts. A combined ratio, a signed intermediate triple and a relationship between phases require different explanations."),
        ("Can the minimum choose the chain", "K40 is directly solvable. Even after all orderings are tried, the global minimum misses a chain. A path carried by an additional field changes that result."),
        ("Interleaved matrices and the family group", "A circulant matrix can encode three roots while failing as a finite-order symmetry generator. Projecting on electric charge does not commute with the proposed matrix construction."),
        ("Testing competing mass constructions", "K106 asks how to read a proposed quadratic correction. Its trace conditions expose a missing coefficient. K115 also corrects the interpretation of a claimed excitation spectrum."),
        ("Coloured mediators without coloured vacua", "Exchanging a heavy coloured scalar gives a concrete colour-preserving contraction. Its rank and magnitude can be checked before invoking a new mass formula."),
        ("A second invariant and the mass response", "The determinant of a root matrix fixes the angle at fixed cone and scale. The rational determinant proposed here gives an angle close to 2/9 with a calculable difference."),
        ("What was assumed in a statistical fit", "The first and later landscape papers differ on the shared Weibull shape. The two independent fits in this review reproduce the concern in K208. The small samples leave a common shape possible."),
        ("Measuring a family basis", "A family projector permits a phase-independent inclusive observable. Goffinet’s coherent sum also requires a right-handed direction. The distinction leads to different tests of lepton alignment."),
        ("The light-quark zero and the origin of a mass", "An ultraviolet zero and a zero in a low-energy scheme are different hypotheses. A mass insertion also needs a mechanism to move all the other windows."),
        ("Two charge sectors in one potential", "K290 has a direct solution with two invariant determinants. K291 places an additional requirement on eigenvectors. Taking them as physical left-handed vectors gives the wrong CKM permutation."),
        ("An inverse circulant and two angles", "The phase of the direct down roots differs from the phase of the inverse roots. Keeping the common mass definition fixed changes the half-angle comparison substantially."),
        ("From compact phases to current tests", "The March half-angle precedent, the down ratios and the angular matching coefficient are separable. The graph 24 calculation tests which part of the spectrum actually affects the loop phase.")
    ]
}


def load(name):
    with (ROOT/"data"/(name+".tsv")).open(encoding="utf-8", newline="") as src:
        return list(csv.DictReader(src, delimiter="\t", quoting=csv.QUOTE_NONE))


pages, posts, refs, mentions, evidence, work, repos = map(
    load, ["pages", "posts", "references", "mentions", "evidence", "actions", "repositories"])
post = {r["post"]: r for r in posts}
reference = {r["id"]: r for r in refs}
actions = {r["key"]: r for r in work}
uses, cites, hits = defaultdict(dict), defaultdict(list), defaultdict(list)
for row in mentions:
    code, rid = row["post"], row["id"]
    method = "direct" if row["method"] in DIRECT else row["method"]
    uses[code].setdefault(rid, method)
    if code not in cites[rid]:
        cites[rid].append(code)
for row in evidence:
    hits[row["id"]].append(row)


def post_path(code):
    return f"{SHELVES[code[0]]}/{int(post[code]['page']):02}.md#{code.lower()}"


def section(rid):
    start = (int(rid[1:])-1)//40*40 + 1
    return f"{start:03}-{min(start+39, len(refs)):03}"


def ref_path(rid):
    return f"references/{section(rid)}.md#{rid.lower()}"


def href(link):
    return link.replace(" ", "%20").replace("(", "%28").replace(")", "%29")


def link(label, target):
    return f"[{label}]({href(target)})" if target else label


def put(path, content):
    path.parent.mkdir(parents=True, exist_ok=True)
    s = content.rstrip()+"\n"
    if "--check" in sys.argv:
        if not path.exists() or path.read_text() != s:
            raise SystemExit(f"stale page {path.name}")
    else:
        path.write_text(s)


def translated(a, prefix):
    return link(a["label"], a["target"] if a["target"].startswith("https://")
                else prefix+a["target"])


def body(code, text):
    return re.sub(r"\b([PK]\d{1,3})\b",
                  lambda m: link(m[1], "../"+post_path(m[1]))
                  if m[1]!=code and m[1] in post else m[1], text)


def render_page(pg):
    t, i = pg["thread"], int(pg["page"])
    heading, lead = INTRO[t][i-1]
    codes = [t+n for n in pg["author_posts"].split(",")]
    nav = ["[All pages](../README.md)", link("Original page", pg["url"]),
           link("Search the review", SITE_URL+"?thread="+t+"&page="+str(i))]
    if i > 1:
        nav.append(link("Previous", f"{i-1:02}.md"))
    if i < 12:
        nav.append(link("Next", f"{i+1:02}.md"))
    parts = [f"# {NAMES[t]}, page {i} · {heading}", " · ".join(nav), lead,
             f"**{len(codes)} posts by Mitchell Porter** among posts {pg['first']}–{pg['last']}. "
             "Entries paraphrase the post and then give our assessment. Reference labels describe coverage before this review.",
             " · ".join(link(c, "#"+c.lower()) for c in codes)]
    for c in codes:
        p = post[c]
        parts += ["### "+c, " · ".join([link("Original #"+c[1:],p["url"]),
                   p["date"], p["subject"]]), body(c,p["contribution"]),
                   "**"+p["verdict"]+"** — "+body(c,p["assessment"]),
                   " · ".join(translated(actions[k], "../") for k in p["actions"].split(","))]
        both = []
        for method, name in (("direct","Direct"), ("context","Context"),
                             ("named","Named"), ("comparison","Comparison"), ("quote","Quoted source")):
            group = []
            for n,m in uses[c].items():
                if m != method:
                    continue
                r = reference[n]
                detail = r["repositories"].replace(",",", ") if r["repositories"] else r["status"]
                group.append(link(n, "../"+ref_path(n))+" ("+detail+")")
            if group:
                both.append("**"+name+"**  "+" · ".join(group))
        if both:
            parts.extend(both)
        else:
            parts.append("No distinct reference identified in this reply.")
    parts.append(" · ".join(nav))
    put(ROOT/SHELVES[t]/f"{i:02}.md", "\n\n".join(parts))


def ref_page(rows):
    key = section(rows[0]["id"])
    both = ["# Sources "+key.replace("-", "–"),
            "[Review](../README.md) · [Register](README.md) · [Evidence and limitations](../method.md)"]
    for r in rows:
        n = r["id"]
        links = []
        if r["source"]:
            title = r["citation"].replace("[",r"\[").replace("]",r"\]")
            links.append(link(title, r["source"]))
        else:
            links.append(r["citation"])
        if r["alternative"] and r["alternative"] != r["source"]:
            alt = r["alternative"]
            name = "DOI" if "doi.org/" in alt else "INSPIRE" if "literature/" in alt else "Other edition or access"
            links.append(link(name,alt))
        both.extend(["### "+n," · ".join(links),
                     " · ".join([LABELS[r["status"]], ACCESS[r["access"]],
                     "Direct in thread" if r["origin"]=="direct" else "Added for identification or comparison"])])
        if r["note"]:
            both.append(r["note"])
        if hits[n]:
            out = []
            for h in hits[n]:
                name = h["repository"]+" · "+h["kind"]
                if h["location"].startswith("p. "):
                    name+=" "+h["location"]
                name+=" · "+h["match"]
                out.append("- "+link(name,h["url"]))
            both.append("\n".join(out))
        citations = [link(c, "../"+post_path(c))+
                     ("" if uses[c][n]=="direct" else " ("+uses[c][n]+")") for c in cites[n]]
        both.append("**Posts**  "+" · ".join(citations))
    put(ROOT/"references"/(key+".md"), "\n\n".join(both))
def register():
    parts = ["# Source register",
             "[Review](../README.md) · [Scope](../method.md) · [All records](../data/references.tsv) · [All links to repositories](../data/evidence.tsv)",
             "The first 422 records occur directly in the discussions. Additional records identify earlier replies, names in the prose and comparisons. A match concerns the work or record. Editions, mirrors and underlying papers are distinguished where they matter.",
             "| Records | Subject | Public matches |\n|---|---|---:|"]
    for i in range(0,len(refs),40):
        chunk = refs[i:i+40]
        ref_page(chunk)
        n = section(chunk[0]["id"])
        thread = "Pairing" if i < 280 else "Both discussions" if i == 280 else "Koide" if i < 400 else "Koide and additions" if i == 400 else "Additions"
        parts.append(f"| [{n}]({n}.md) | {thread} | {sum(r['status']=='public' for r in chunk)} |")
    parts += ["", "## Repository snapshots", "",
              "Each match links to one representative location per source per repository. Further citations to the same source inside one repository are not counted again.", "",
              "| Snapshot | Text | PDF | Archives | Issues | Matching records |",
              "|---|---:|---:|---:|---:|---:|"]
    for r in repos:
        name = r["repository"]
        desc = link(name+" "+r["commit"][:8],"https://github.com/arivero/"+name+"/tree/"+r["commit"])
        parts.append("| "+desc+" | "+" | ".join(r[k] for k in ("texts","pdfs","archives","issues","hits"))+" |")
    put(ROOT/"references"/"README.md","\n\n".join(parts[:3])+"\n\n"+"\n".join(parts[3:]))


def site():
    entries = []
    for p in posts:
        c = p["post"]
        entries.append([c, p["date"],int(p["page"]),p["url"],p["subject"],p["verdict"],
                        p["contribution"],p["assessment"],p["actions"].split(","),list(uses[c].items())])
    sources = {}
    for r in refs:
        n = r["id"]
        sources[n] = [r["citation"],r["source"], LABELS[r["status"]],r["repositories"],
                      r["note"],r["alternative"], ACCESS[r["access"]],
                      [[v["repository"], v["badge"] if "badge" in v else v["kind"],
                        v["url"],v["match"],v["path"]] for v in hits[n]]]
    obj = {"posts":entries, "refs":sources,
           "work":{k:[w["label"],w["target"]] for k,w in actions.items()},
           "pages":{p["thread"]+p["page"]:[*INTRO[p["thread"]][int(p["page"])-1],
                    p["url"], p["first"], p["last"]] for p in pages}}
    payload = json.dumps(obj,ensure_ascii=False,separators=(',',':')).replace("<",r"\u003c")
    text = (ROOT/"browser.html.in").read_text().replace("__DATA__", payload)
    put(SITE/"index.html",text)


def front():
    parts = [(ROOT/"overview.md.in").read_text().rstrip()]
    for t in SHELVES:
        parts.append(f"## {NAMES[t]} page by page")
        rows = ["| Review | Forum range | Posts by Porter | Direct mentions |",
                "|---|---|---:|---:|"]
        for p in pages:
            if p["thread"] != t:
                continue
            i = int(p["page"])
            label = f"{i}. "+INTRO[t][i-1][0]
            panel = link(label,SHELVES[t]+f"/{i:02}.md")
            span = link(p["first"]+"–"+p["last"], p["url"])
            codes = [t+n for n in p["author_posts"].split(",")]
            mentions_count = sum(r["post"] in codes and r["method"] in DIRECT for r in mentions)
            rows.append(f"| {panel} | {span} | {len(codes)} | {mentions_count} |")
        parts.append("\n".join(rows))
    parts.extend(["## Data and reproduction",
                  "Use the [source register](references/README.md) for all 524 records and [methods](method.md) for the limits of each claim. "
                  "The [reader](https://arivero.github.io/physres2/porter/) filters the posts by thread, page, subject, decision and repository. It also searches titles and identifiers.",
                  " · ".join(link(a.title(), "data/"+a+".tsv") for a in
                             ("posts","pages","mentions","references","evidence","repositories","actions")),
                  "Run the offline checks and regenerate the pages with Python 3 from this folder.",
                  "~~~sh\npython3 verify.py\npython3 checks/controls.py\npython3 checks/shapes.py\npython3 render.py --check\n~~~",
                  "Omit the last command's flag to rebuild the page files and browser. The individual papers link their scripts and state their own dependencies."])
    put(ROOT/"README.md","\n\n".join(parts))


if __name__ == "__main__":
    for pg in pages:
        render_page(pg)
    register()
    front()
    site()
    print(f"{len(pages)} pages, {len(posts)} posts, {len(refs)} records, {len(evidence)} repository links")
