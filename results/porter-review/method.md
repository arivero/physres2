# What was checked

[Review](README.md) · [Register](references/README.md) · [Search](https://arivero.github.io/physres2/porter/)

## Reading the discussions

On 12 December 2026 we used the public HTML of [the pairing thread](https://www.physicsforums.com/threads/pairing-mechanism-for-low-energy-supersymmetry-in-string-theory.485247/) and [the Koide thread](https://www.physicsforums.com/threads/what-is-new-with-koide-sum-rules.551549/). The pairing thread is also referred to as *The Wrong Turn of String Theory*. The identifiers 485247 and 551549 disambiguate changes of title. We read pages 1–12 of **both** threads. The HTML has continuous visible numbering 1–356 and 1–358, including 165 and 97 posts respectively by the account displayed as mitchell porter, user 103130. Quotes from others were separated from the author's own text. The post IDs and links are retained. The dates use the calendar date in the captured HTML timestamp. The last included Koide contribution is dated 8 December.

The [page manifest](data/pages.tsv) gives the range, all included post numbers, original URLs and SHA-256 digests of the captured pages. Adverts, timestamps and page layout can change a digest without changing a contribution. The optional HTML check compares the actual post numbers and IDs. A deleted, private, invisible or subsequently edited post is outside the snapshot. Some early posts contain incomplete anchor text. An unrecoverable missing sentence is not reconstructed as a claim.

The four scans on P92, P94 and P98 were read visually. They remain with the originals. The repository contains our paraphrases, analysis, data about references and new calculations. No bulk forum transcript is redistributed.

## Interpreting an entry

Each contribution receives a summary and a separate evaluation. A short correction or question still has an entry. Each links to work in this review or a dedicated calculation, often with a further issue. One calculation can answer several posts. A separate ticket is useful when there is a specific scientific quantity left to derive. The appearance of a reference in the register does not imply endorsement.

* **Result** records a specific calculation completed here. The scope is the one stated in the entry.
* **Keep** preserves a useful distinction, construction or diagnostic.
* **Test** identifies a proposed mechanism with a concrete observable or calculation still needed.
* **Revise** changes an assumption, interpretation or conclusion.
* **Correction** records a correction by Porter or a checked correction to a specific claim. The text identifies which.
* **Compare** identifies a controlled alternative or precedent.
* **Context** retains a signpost or clarification without an independent numerical claim.
* **Set aside** applies to the specific route described, with the reason and possible escape in the entry.

## What counts as a reference

The [mention table](data/mentions.tsv) preserves 396 hyperlinks, 66 further printed URLs, four attachments and two otherwise unlinked identifiers in the author's own material. User tags without a subject were omitted. These 468 occurrences cover 467 post–source pairs. K219 links two versions of the same preprint. The direct keys consist of 274 arXiv identifiers, 20 INSPIRE records and 128 other web resources including the four scans. The pairing thread uses 287 of the direct keys and the Koide thread 141. Six occur in both.

The [register](data/references.tsv) groups arXiv versions by base identifier, INSPIRE by record number and other links by normalized URL. Mirrored PDFs, journals, books, talks, individual discussions, web sections and preprints can therefore describe related material under different keys. Original targets appear in the mention table. A title in the register is bibliographic identification. For an untitled or broken web page the label describes the subject or domain. A cited page may have changed since the post.

| Label | Meaning |
|---|---|
| Direct | An anchor, printed URL, attachment or bare identifier from Porter. |
| Context | A work named in the prose or identified through a referenced post or citation trail. |
| Named | An author, work or programme mentioned without a direct identifier. Some have no unique publication. |
| Comparison | A related example supplied to test a suggestion. The choice of this particular item is ours. |
| Quote | Source in the quoted question to which the author explicitly responds, kept separate. |

The additional 102 records include 12 topics without a unique publication. There are also additional uses of direct keys. An appearance in another person's quoted text alone was never counted as a direct reference. Earlier self-quotes point to their original posts. R379 distinguishes the two editions linked by K219. R318 and R381 retain old links to the Goffinet thesis. R490 supplies a working INSPIRE route. R518 uses the March 23 edition, which contains results absent from the earlier local version.

## Repository search

The [snapshot table](data/repositories.tsv) fixes the branches and exact pre-contribution revisions used for comparison. The scope is the active public particle-physics and adjacent mathematical-physics projects in the workspace. It includes the Yang–Mills review branch. Physres1 was outside the selected Standard Model scope. For Chatpublic the body scan covers the shared project files and the relevant discussion directories on the quark–antiquark string, chiral gauge theory, nuclear and particle scales, family gauge exchange, spectral critical dimensions, statics and scale, and the fixed-time Yang–Mills gap. Historical material in ConnesKK is excluded from evidence. Local-only study directories are reported separately. This is a fixed comparison, not a claim about every GitHub repository or changes made later the same day.

The scan includes 15,255 tracked text files, 463 extractable PDFs, nine archives with readable material and 104 captured GitHub issues with available comments, including closed issues. The Yang–Mills project had issues disabled. Another 404 paths contained media, data or other formats checked by path. Of 28 entries without usable extraction, 25 were empty and three were PDFs. The latter are a Chatpublic figure named puRURU, the Witten Morse-theory scan in physres5 and an Edleston letter scan in navstokgap. The separate physres5 source-fragment files were searched. Optical recognition was not applied to these three PDFs.

Search terms included arXiv numbers, INSPIRE records, DOIs, titles and their nontrivial alternatives, exact links, selected filenames, spelling variants and bibliographic keys. Matching normalized Unicode, punctuation, common TeX wrappers, whitespace and case. Data-like numbers were checked against raw text and context. Ambiguous phrases such as the generic description of a supersymmetric Standard Model were excluded as stand-alone evidence. The [evidence table](data/evidence.tsv) provides one representative location, match type and normalized token for each of 213 source–repository combinations. PDF locations count PDF pages. A source text or PDF is distinguished from a citation inside a different article, a code reference, a catalogue entry or an issue. A match for a work linked through multiple editions does not prove that the linked edition was stored. GitHub issues remain mutable even when the file revision is fixed.

| Earlier coverage | Direct keys | Additional keys |
|---|---:|---:|
| Public repository match | 62 | 43 |
| Local material only, beyond the earlier thread indexes | 15 | 7 |
| Earlier local forum index only | 135 | 1 |
| No matching record located in scope | 210 | 39 |
| No uniquely identified publication | 0 | 12 |

The secondary search examined 1,195 local study files, including untracked or ignored source copies and older bibliographies, plus a targeted check of the local AI viXra archive for Ndiaye. Fourteen private PDFs had no usable extraction. A local citation can itself be in a reference list. Local paths and third-party copies are not published. **No match** is a search result, not proof of absence. A differently titled translation, unindexed image or an unnamed author reference can defeat the search.

## Reading depth

The two discussions were reviewed post by post. The cited works received different levels of examination. Records resolved from INSPIRE or Crossref alone are labelled as metadata. Selected PDFs were checked at the relevant equations, tables, abstracts or bibliographies. This label does not claim that every proof was checked. Web links are retained even where the hosting service denied access or the old URL failed. For the earlier Bogoliubov lead R519 the public abstract was available, while the full text was inaccessible. The two-band Hamiltonian is an independent test. The two linked AI conversations are research leads and are not used to substantiate any result.

The new papers state their own hypotheses, computations and limits. Benchmark masses illustrate particular conventions. They are neither a uniform data release nor a collection of independent predictions. A research ticket remains open whenever the physical match or an independent test is still needed.

## Print and archive checks

[The 107-page edition](../../docs/porter-review.pdf) includes the post assessments, clickable citations and evidence links. The longer derivations are in the individual linked notes. Rebuild with `python3 print_review.py` from this folder using XeLaTeX, TikZ, TeX Gyre Pagella, Lato and DejaVu Sans. No original forum material is needed for this step.

With public HTML snapshots in a directory, `python3 verify.py --forum DIR` checks the visible post sequence and account matches using BeautifulSoup. The expected capture names are `485247-p1.html` through `485247-p12.html`, and the corresponding `551549` files. For repositories cloned under their public names with the pinned revisions available, `python3 verify.py --checkouts DIR` reads those objects and uses pdftotext for PDFs. Add `--issues` to check the four issue locations through the GitHub CLI. An evidence token locates the match. The classification of its context remains a human reading decision.
