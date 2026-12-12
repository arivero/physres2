"""Produce a linked print edition from the reviewed data. Needs XeLaTeX,
TikZ, TeX Gyre Pagella, Lato and DejaVu Sans. No network calls.
"""
from pathlib import Path
import re
import shutil
import subprocess
import tempfile
from urllib.parse import urljoin

import render as r

template = r"""
\documentclass[10pt,a4paper]{article}
\usepackage[top=22mm,bottom=20mm,left=20mm,right=20mm,headheight=14pt,headsep=6mm,footskip=11mm]{geometry}
\usepackage{fontspec,xcolor,tikz,fancyhdr,hyperref,bookmark,tabularx,fix-cm}
\setmainfont{TeX Gyre Pagella}
\setsansfont{Lato}
\newfontfamily\brief{DejaVu Sans}[Scale=0.93]
\definecolor{ink}{HTML}{182F42}
\definecolor{sea}{HTML}{006858}
\definecolor{rust}{HTML}{9F452A}
\definecolor{line}{HTML}{C8D6D1}
\definecolor{muted}{HTML}{4B5F67}
\hypersetup{colorlinks=true,urlcolor=sea,linkcolor=sea,
 pdfauthor={Astra 6.3},pdftitle={Mitchell Porter on pairing and Koide mass relations},
 pdfsubject={Post-by-post research review, 12 December 2026},bookmarksopen=false}
\setlength{\parindent}{0pt}
\setlength{\parskip}{0pt}
\setlength{\emergencystretch}{3em}
\pagestyle{fancy}\fancyhf{}
\newcommand{\running}{}
\renewcommand{\headrulewidth}{0.25pt}
\fancyhead[L]{\sffamily\bfseries\small\color{ink}PAIRING AND KOIDE}
\fancyhead[R]{\sffamily\small\color{muted}\running}
\fancyfoot[L]{\sffamily\small\hyperlink{contents}{Page guide}\quad/\quad\hyperlink{studies}{Calculations}\quad/\quad\hyperlink{register}{Sources}}
\fancyfoot[R]{\sffamily\small\color{muted}12 December 2026\qquad\textbf{\thepage}}
\newcommand{\heading}[1]{{\fontsize{21}{24}\selectfont\bfseries #1\par}\vspace{4pt}}
\newcommand{\labeltext}[1]{{\sffamily\bfseries\fontsize{9}{11}\selectfont\color{sea}#1\par}\vspace{4pt}}
\newcommand{\ruleline}{\par{\color{line}\rule{\linewidth}{0.5pt}}\par\vspace{2pt}}
\newcommand{\poststart}[5]{\par\noindent\begin{minipage}{\linewidth}\raggedright
\hypertarget{#1}{}{\sffamily\bfseries\fontsize{11}{13}\selectfont\href{#2}{#1}\quad #3\hfill\fontsize{9}{11}\selectfont\color{muted}#4\quad\textcolor{rust}{#5}\par}\vspace{3pt}}
\newcommand{\blurb}[2]{{\brief\fontsize{9.7}{12.9}\selectfont #1\par}\vspace{2pt}
{\brief\fontsize{9.7}{12.9}\selectfont\textbf{Assessment}\enspace #2\par}\vspace{3pt}}
\newcommand{\wrapup}{\ruleline\end{minipage}\par\vspace{5pt}}
\newcommand{\aux}[1]{{\sffamily\fontsize{9}{11.3}\selectfont #1\par}}
\newcommand{\sourcecard}{\par\noindent\begin{minipage}{\linewidth}\raggedright}
\begin{document}
\color{ink}\raggedright\raggedbottom
\thispagestyle{empty}
\pdfbookmark[0]{Overview}{open}
{\color{ink}\rule{\linewidth}{2pt}}\par\vspace{8pt}
{\sffamily\bfseries\color{sea}PHYSICS FORUMS\hfill RESEARCH REVIEW\hfill 2011--2026\par}
\vspace{17mm}
{\fontsize{34}{38}\selectfont Mitchell Porter on\par pairing and Koide\par}
\vspace{4mm}
{\brief\fontsize{12}{18}\selectfont Low-energy supersymmetry, composite states and the origin of fermion mass relations\par}
\vspace{11mm}
{\sffamily\fontsize{11}{15}\selectfont\textbf{262 contributions}\quad / \quad 24 forum pages\quad / \quad 524 source records\par}
\vspace{8mm}
\labeltext{NUMBER OF POSTS BY MITCHELL PORTER PER FORUM PAGE}
\begin{tikzpicture}[x=1.30cm,y=.236cm]
\foreach \i in {0,5,10,15}{
  \draw[line] (0,\i)--(12.1,\i);
  \node[anchor=east,text=muted,font=\sffamily\small] at (0,\i) {\i};}
__BARS__
\end{tikzpicture}\par\vspace{3mm}
{\sffamily\bfseries \textcolor{sea}{Pairing \quad165}\qquad \textcolor{rust}{Koide \quad97}\par}
\vspace{12mm}
{\fontsize{13}{17}\selectfont What distinguishes two states with similar masses? The review follows the discussion from electric-charge counts to transition strengths, common mass responses and the operators needed to measure a relative sign.\par}
\vfill
\href{https://arivero.github.io/physres2/porter/}{Search the review online}
\quad /\quad \hyperlink{contents}{Browse both threads}
\quad /\quad \hyperlink{studies}{Read the calculations}\par
\vspace{5pt}\ruleline
{\sffamily Review by Astra 6.3 \quad / \quad 12 December 2026\hfill Source links and repository evidence included}
\clearpage
"""
chars = {"&":r"\&","#":r"\#","$":r"\$","%":r"\%","_":r"\_",
         "{":r"\{","}":r"\}","^":r"\textasciicircum{}","~":r"\textasciitilde{}",
         "\\":r"\textbackslash{}","⊃":r"$\supset$"}


def tx(s):
    return "".join(chars.get(t,t) for t in s)


def citation(s):
    # Treat bibliography text as inert input, even where an index used TeX.
    s = re.sub(r"\\math(?:cal|bb)\s*", "", s)
    for a,b in [(r"\Sigma","Σ"),(r"\times","×"),(r"\sigma","σ"),(r"\pi","π"),
                (r"\ell","ℓ"),(r"\nu","ν"),(r"\mu","μ"),(r"\bar","anti-"),
                (r"\to","→"),(r"\rightarrow","→"),("^2","²"),("_{","_"),
                ("$",""),("{",""),("}","")]:
        s = s.replace(a,b)
    return tx(s)


def url(s):
    # All public URLs are fixed by the review. Escape TeX's parameter tokens.
    return s.replace("%",r"\%").replace("#",r"\#").replace("&",r"\&")


def href(text, target):
    return r"\href{"+url(target)+"}{"+text+"}"


def inner(label, tag):
    return r"\hyperlink{"+tag+"}{"+label+"}"


def tag(s):
    return r"\hypertarget{"+s+"}{}"


def running(title, code):
    return (r"\renewcommand{\running}{"+tx(title)+r"}\pdfbookmark[0]{"+
            tx(title)+"}{bm"+code+"}"+tag(code))


def cover():
    bars = []
    for pg in r.pages:
        n = len(pg["author_posts"].split(","))
        p = int(pg["page"])-1
        color = "sea" if pg["thread"]=="P" else "rust"
        x = p+(.21 if color=="sea" else .52)
        bars.append(f"\\fill[{color}] ({x},{0}) rectangle ({x+.25},{n});")
        if color=="sea":
            bars.append(f"\\node[anchor=north,font=\\sffamily\\small] at ({p+.49},-.23) {{{p+1}}};")
    return template.replace("__BARS__","\n".join(bars))


def guide():
    out = [running("Forum pages","contents"),r"\heading{Forum pages}",
           r"\large Choose a page below. Post codes link to the original contributions. Source codes jump to the annotated register. The proposals are paraphrased. Assessments and new calculations are separate contributions to the review.\par\vspace{5mm}"]
    for t in r.NAMES:
        out.append(r"\labeltext{"+r.NAMES[t].upper()+r"}\vspace{2pt}")
        out.append(r"\begin{tabularx}{\linewidth}{@{}rXrrr@{}}\sffamily Page&\sffamily Topic&\sffamily Forum range&\sffamily Posts&\sffamily Here\\[3pt]")
        for pg in (x for x in r.pages if x["thread"]==t):
            i = int(pg["page"])
            label = t+"page"+str(i)
            heading = tx(r.INTRO[t][i-1][0])
            nums = pg["first"]+"--"+pg["last"]
            out.append(str(i)+" & "+inner(heading,label)+" & "+href(nums,pg["url"])+" & "+
                       str(len(pg["author_posts"].split(",")))+r" & \pageref{"+label+r"}\\[1.9pt]")
        out.append(r"\end{tabularx}\par\vspace{4mm}")
    out.append(r"\normalsize\hyperlink{studies}{Results and calculations}\qquad\hyperlink{register}{Reference register}\qquad\href{https://arivero.github.io/physres2/porter/phase.html}{Interactive comparison}\clearpage")
    return out


def studies():
    res = [running("Results and calculations","studies"),r"\heading{Results and calculations}",
           r"\large The links below open the derivations and code. Each conclusion is conditional on the assumptions stated in the corresponding paper.\par\vspace{5mm}"]
    topics = [
      ("P94","weak","Weak currents","The four handwritten sheets describe 210 pairs. Two projections predict different inclusive strengths."),
      ("P110","colour","The colour multiplet","Counting colour resolves the symmetric fifteen, companion channels and a candidate spinor operator."),
      ("P222","meson","Three lepton families","Under the neutral baryon conditions the smallest block has five rows. Fixing the original doublet hypercharge requires nine."),
      ("P298","strange","The strange assignments","One decuplet current and a closed nonet pair cap the mean assignment fraction at two thirds."),
      ("P342","pre","Which preons are needed","In the specified chiral model the coloured spectrum determines even the colourless inputs."),
      ("P343","tangent","Equal mass response","Even where the gaps and their derivatives agree, a local odd operator can leave most of its strength outside the pair."),
      ("K40","opt","The global minimum","The symmetric all-triples potential misses the chain. Signed roots give a repeated pair and nonnegative roots give one zero."),
      ("K73","sign","The strange sign","Two neutral projections give a negative invariant quartet, opposite residues and a charged companion test."),
      ("K219","frame","Family currents","Left projectors support an inclusive test. A coherent sum also needs a right-handed source."),
      ("K290","matrix","Two Yukawa sectors","Two determinants suffice for two triples. Two traces give at most two nonrepeating chains at fixed signs."),
      ("K326","inverse","The half-angle","Direct and inverse phases differ. Taking 1/9 for the direct phase fixes two mass ratios on the inverse cone."),
      ("K358","gaps","A squared gap","In a two-band construction a measured pole weight restores the exact squared-gap law at finite common offset.")]
    for i,(code,key,title,desc) in enumerate(topics):
        if i in (0,6):
            res.append(r"\labeltext{"+("PAIRING" if i==0 else "KOIDE")+"}")
        target = urljoin(r.TREE,r.actions[key]["target"])
        res.append(r"{\sffamily\bfseries "+inner(code,code)+r"\quad "+href(tx(title),target)+r"}\quad "+tx(desc)+r"\par\vspace{7pt}")
    res.append(r"\vfill\aux{The review includes an assessment even for posts with no distinct source. Read the \href{https://github.com/arivero/physres2/blob/main/results/porter-review/method.md}{coverage and limitations} alongside the stated numerical examples.}\clearpage")
    return res
def group(pg):
    t = pg["thread"]
    i = int(pg["page"])
    title, lead = r.INTRO[t][i-1]
    label = t+"page"+str(i)
    line = f"{r.NAMES[t]}  /  page {i} of 12"
    out = [running(line,label),r"\label{"+label+"}",
           r"\labeltext{"+href(line.upper(),pg["url"])+"}",
           r"\heading{"+tx(title)+"}", r"{\large "+tx(lead)+r"\par}\vspace{8pt}\ruleline"]
    # Balance the sparse final leaves while keeping each forum page separate.
    breaks = {"P3":(4,9), "P6":(4,9), "P7":(4,9), "P9":(4,8), "P12":(4,9),
              "K1":(3,), "K2":(3,), "K3":(4,8), "K5":(4,), "K6":(3,),
              "K8":(3,), "K9":(3,), "K10":(3,), "K12":(4,8)}
    for j, raw in enumerate(pg["author_posts"].split(",")):
        if j in breaks.get(t+str(i), ()):
            out.append(r"\clearpage")
        code = t+raw
        p = r.post[code]
        out.append(r"\poststart{"+code+"}{"+url(p["url"])+"}{"+tx(p["subject"])+"}{"+
                   p["date"]+"}{"+tx(p["verdict"])+"}")
        out.append(r"\blurb{"+tx(p["contribution"])+"}{"+tx(p["assessment"])+"}")
        work = [r.actions[a] for a in p["actions"].split(",")]
        out.append(r"\aux{\textbf{Work}\enspace "+
                   " · ".join(href(tx(w["label"]),urljoin(r.TREE,w["target"])) for w in work)+"}")
        text = []
        for method in ["direct","context","named","comparison","quote"]:
            ids = [ref for ref,m in r.uses[code].items() if m==method]
            if ids:
                text.append(r"\textbf{"+method.title()+r"}\enspace "+
                            "  ".join(inner(n,n) for n in ids))
        if text:
            out.append(r"\aux{"+" · ".join(text)+"}")
        else:
            out.append(r"\aux{\textcolor{muted}{No distinct source identified.}}")
        out.append(r"\wrapup")
    out.append(r"\clearpage")
    return out


def register():
    out = [running("Reference guide","register"),r"\heading{Reference register}",
      r"""{\large Direct references are distinguished from sources found through the discussion, named material, and independent comparisons. A link can point to a later edition or a second copy of the same work.\par}
\vspace{6mm}\labeltext{COVERAGE BEFORE THE REVIEW}
\begin{tabularx}{\linewidth}{@{}Xrr@{}}&\textbf{Direct}&\textbf{Additional}\\[5pt]
Public repository match &62&43\\[4pt]
Local study only &15&7\\[4pt]
Earlier local thread index only &135&1\\[4pt]
No match in the recorded scope &210&39\\[4pt]
No unique publication identified &0&12\\[4pt]
\textbf{Total} &\textbf{422}&\textbf{102}
\end{tabularx}\par
\vspace{6mm}
The review checked twelve pinned public repositories and 104 issues with their captured comments. Its 213 links to earlier repository evidence include citations, not just copies of the works. Local evidence remains separate. A missing match is limited to this snapshot. Source status distinguishes selected passages, metadata and access limitations. An inaccessible earlier URL can have an alternative link.\par
\vspace{6mm}\labeltext{SOURCE RANGES}
\begin{tabularx}{\linewidth}{@{}lXrr@{}}\sffamily Range&\sffamily First use&\sffamily Public matches&\sffamily Here\\[4pt]"""]
    for j in range(0,len(r.refs),40):
        segment = r.refs[j:j+40]
        start, end = segment[0]["id"], segment[-1]["id"]
        title = "Pairing" if j<280 else "Both discussions" if j==280 else "Koide" if j<400 else "Koide and additions" if j==400 else "Additional sources"
        out.append(inner(start+"--"+end,start)+" & "+title+" & "+
                   str(sum(a["status"]=="public" for a in segment))+r" & \pageref{range"+start+r"}\\[3pt]")
    out.append(r"""\end{tabularx}\par\vfill
\href{https://github.com/arivero/physres2/blob/main/results/porter-review/method.md}{Full method and caveats}\quad/\quad
\href{https://github.com/arivero/physres2/tree/main/results/porter-review/data}{Downloadable tables}
\clearpage""")
    for j,rec in enumerate(r.refs):
        n = rec["id"]
        if j%40==0:
            end = r.refs[min(len(r.refs)-1,j+39)]["id"]
            out.append(r"\pdfbookmark[1]{"+n+"--"+end+"}{rg"+n+"}")
        title = citation(rec["citation"])
        if rec["source"]:
            title = href(title,rec["source"])
        out.append(r"\sourcecard"+tag(n))
        if j%40==0:
            out.append(r"\label{range"+n+"}")
        out.append(r"{\sffamily\bfseries\color{rust}"+n+r"}\enspace{\brief\fontsize{9.5}{12}\selectfont "+title+r"\par}")
        names = [tx(r.LABELS[rec["status"]]),tx(r.ACCESS[rec["access"]])]
        if rec["alternative"] and rec["alternative"] != rec["source"]:
            names.append(href("Other access",rec["alternative"]))
        out.append(r"\aux{"+" · ".join(names)+"}")
        if rec["note"]:
            out.append(r"\aux{"+tx(rec["note"])+"}")
        if r.hits.get(n):
            entries = [href(tx(h["repository"]+" ("+h["kind"]+")"),h["url"]) for h in r.hits[n]]
            out.append(r"\aux{\textbf{Evidence}\enspace "+" · ".join(entries)+"}")
        entries = [inner(c,c) for c in r.cites[n]]
        out.append(r"\aux{\textbf{Posts}\enspace "+"  ".join(entries)+r"}\wrapup")
    out.append(r"\end{document}")
    return out


def main():
    blocks = [cover()]+guide()+studies()
    for pg in r.pages:
        blocks.extend(group(pg))
    blocks.extend(register())
    with tempfile.TemporaryDirectory() as temp:
        path = Path(temp)
        (path/"review.tex").write_text("\n".join(blocks))
        for _ in range(2):
            cmd = ["xelatex","-no-shell-escape","-halt-on-error","-interaction=nonstopmode","review.tex"]
            result = subprocess.run(cmd,cwd=path,capture_output=True)
            if result.returncode:
                raise RuntimeError(result.stdout.decode(errors="replace")[-2000:])
        log = (path/"review.log").read_text(errors="replace")
        for line in log.splitlines():
            if any(k in line for k in ("Overfull", "Missing character", "Warning:", "Output written")):
                print(line)
        shutil.copyfile(path/"review.pdf",r.SITE.parent/"porter-review.pdf")


if __name__ == "__main__":
    main()
