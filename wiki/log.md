# Log

Append-only timeline of operations against the wiki (ingests now;
queries and lints later). Newest entries are appended at the bottom.

Each entry is a level-2 heading of the form:

```
## [<date>] <operation>: <subject>
```

so the log stays greppable by the stable `## [` prefix.

<!-- entries appended below this line -->

## [2026-06-22] ingest: Formal methods and the future of programming

- source: https://blog.janestreet.com/formal-methods-at-jane-street-index/ (converter: jina)
- summary: [[formal-methods-and-the-future-of-programming|Formal methods and the future of programming]]
- hubs touched: [[jane-street|Jane Street]], [[yaron-minsky|Yaron Minsky]], [[formal-methods|Formal Methods]], [[type-systems|Type Systems]], [[agentic-coding|Agentic Coding]], [[ocaml|OCaml]], [[oxcaml|OxCaml]] (all created)

## [2026-06-23] ingest: Plotnine: a grammar of graphics for Python

- source: https://plotnine.org/ (converter: jina)
- summary: [[plotnine-a-grammar-of-graphics-for-python|Plotnine: a grammar of graphics for Python]]
- hubs touched: [[plotnine|Plotnine]], [[grammar-of-graphics|Grammar of Graphics]], [[ggplot2|ggplot2]], [[python|Python]], [[data-visualization|Data Visualization]] (all created)

## [2026-06-23] ingest: Karpathy's LLM-Wiki pattern

- source: https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f (converter: jina)
- summary: [[karpathys-llm-wiki-pattern|Karpathy's LLM-Wiki pattern]]
- hubs touched: [[andrej-karpathy|Andrej Karpathy]], [[llm-wiki|LLM Wiki]], [[retrieval-augmented-generation|Retrieval-Augmented Generation]], [[personal-knowledge-management|Personal Knowledge Management]], [[obsidian|Obsidian]], [[memex|Memex]] (all created)

## [2026-06-23] query: When to create an analysis entry

- question: What does Karpathy's llm-wiki article say about when to create an analysis entry?
- analysis: [[when-to-create-an-analysis-entry|When to create an analysis entry]]
- sources cited: [[karpathys-llm-wiki-pattern|Karpathy's LLM-Wiki pattern]], [[llm-wiki|LLM Wiki]]

## [2026-06-23] ingest: Satya Nadella: A frontier without an ecosystem is not stable

- source: https://x.com/satyanadella/status/2066182223213293753/ (converter: jina)
- summary: [[satya-nadella-a-frontier-without-an-ecosystem-is-not-stable|Satya Nadella: A frontier without an ecosystem is not stable]]
- hubs touched: [[satya-nadella|Satya Nadella]], [[microsoft|Microsoft]], [[human-capital|Human Capital]], [[token-capital|Token Capital]], [[learning-loop|Learning Loop]] (all created)

## [2026-06-23] ingest: How LLMs Actually Work

- source: https://www.0xkato.xyz/how-llms-actually-work/ (converter: jina, --images)
- summary: [[how-llms-actually-work|How LLMs Actually Work]]
- hubs touched: [[0xkato|0xkato]], [[transformer|Transformer]], [[attention-mechanism|Attention Mechanism]], [[large-language-model|Large Language Model]] (all created)
- images: 8 figures localized to raw/assets/2026-06-23-how-llms-actually-work/; 2 promoted to wiki/assets/ (transformer-pipeline.png, transformer-attention-heatmap.png)

## [2026-06-23] ingest: Why Janet?

- source: https://ianthehenry.com/posts/why-janet/ (converter: jina)
- summary: [[why-janet|Why Janet?]]
- hubs touched: [[ian-henry|Ian Henry]], [[janet|Janet]], [[lisp|Lisp]] (all created)
- images: none (text article)

## [2026-06-23] ingest: The Janet Programming Language

- source: https://janet-lang.org/ (converter: jina)
- summary: [[the-janet-programming-language|The Janet Programming Language]]
- hubs touched: [[janet|Janet]], [[lisp|Lisp]], [[ian-henry|Ian Henry]] (all existing; appended to Sources)
- images: none (text page)

## [2026-06-23] ingest: Bayesian modeling for unknown coordinates

- source: https://christopherkrapu.com/blog/2026/dont-know-where-your-data-is-from/ (converter: jina)
- summary: [[bayesian-modeling-for-unknown-coordinates|Bayesian modeling for unknown coordinates]]
- hubs touched: [[christopher-krapu|Christopher Krapu]], [[bayesian-inference|Bayesian Inference]], [[gaussian-process|Gaussian Process]], [[pymc|PyMC]] (all created)
- images: none (figure is code-generated, not in page markup)

## [2026-06-23] ingest: The Smallest Brain You Can Build

- source: https://ranpara.net/posts/perceptron-explained-from-scratch/ (converter: jina)
- summary: [[the-smallest-brain-you-can-build|The Smallest Brain You Can Build]]
- hubs touched: [[perceptron|Perceptron]], [[neural-network|Neural Network]] (both created)
- images: none (post uses interactive JS demos, no static figures)

## [2026-06-23] ingest: MCP is dead

- source: https://www.quandri.io/engineering-blog/mcp-is-dead (converter: jina)
- summary: [[mcp-is-dead|MCP is dead]]
- hubs touched: [[model-context-protocol|Model Context Protocol]], [[chloe-kim|Chloe Kim]], [[quandri|Quandri]] (created); [[large-language-model|Large Language Model]], [[agentic-coding|Agentic Coding]] (existing; appended to Sources)
- images: none (text post)

## [2026-06-23] ingest: Choosing to Stay Human

- source: https://www.oneusefulthing.org/p/choosing-to-stay-human (converter: jina)
- summary: [[choosing-to-stay-human|Choosing to Stay Human]]
- hubs touched: [[ethan-mollick|Ethan Mollick]], [[cognitive-surrender|Cognitive Surrender]] (both created)
- images: 4 localized to raw/assets/2026-06-23-choosing-to-stay-human/; img-1 (AI-writing parody) and img-2 (learning-mode screenshots) distilled to prose, img-3/img-4 (meta-joke) dropped; none promoted to wiki/assets/

## [2026-06-24] ingest: A Programmable Programming Language

- source: https://dl.acm.org/doi/10.1145/3127323 (converter: docling, from local PDF)
- summary: [[a-programmable-programming-language|A Programmable Programming Language]]
- hubs touched: [[racket|Racket]], [[language-oriented-programming|Language-Oriented Programming]], [[domain-specific-language|Domain-Specific Language]], [[matthias-felleisen|Matthias Felleisen]] (created); [[lisp|Lisp]], [[type-systems|Type Systems]] (existing; appended to Sources)
- images: none (PDF route; figures are code/diagrams, not localized)
- note: initial Jina capture of the ACM URL hit a Cloudflare bot wall; re-captured from a locally downloaded PDF via Docling. New tags: racket, language-oriented-programming, domain-specific-languages.

## [2026-06-29] ingest: libscheme: Scheme as a C Library

- source: https://github.com/bwbensonjr/libscheme/blob/main/src/doc/libscheme.md (raw URL fed to converter: https://raw.githubusercontent.com/bwbensonjr/libscheme/main/src/doc/libscheme.md; converter: markitdown, from text/plain Markdown)
- summary: [[libscheme-scheme-as-a-c-library|libscheme: Scheme as a C Library]]
- hubs touched: [[scheme|Scheme]], [[brent-benson|Brent W. Benson Jr.]] (created); [[lisp|Lisp]] (existing; appended to Sources)
- images: none (Markdown source; figures are inline code listings)
- note: source was already Markdown; the GitHub blob URL serves text/html (would route to Jina), so the raw.githubusercontent.com URL was used to get text/plain → MarkItDown passthrough. New tag: scheme.

## [2026-06-29] ingest: Porting Racket to Chez Scheme

- source: https://users.cs.utah.edu/~mflatt/tmp/rkt-on-chez.pdf (converter: docling, from PDF)
- summary: [[porting-racket-to-chez-scheme|Porting Racket to Chez Scheme]]
- hubs touched: [[chez-scheme|Chez Scheme]], [[matthew-flatt|Matthew Flatt]] (created); [[racket|Racket]], [[scheme|Scheme]], [[lisp|Lisp]], [[brent-benson|Brent W. Benson Jr.]] (existing; appended to Sources, strengthened Racket lineage note)
- images: none (PDF route; figures are diagrams/plots, not localized)
- note: source PDF is anonymized for review; attributed to Matthew Flatt et al. (ICFP 2019) per the user. This paper cites [[libscheme-scheme-as-a-c-library|libscheme]] (Benson 1994) as Racket's 1995 starting point. New tags: language-implementation, chez-scheme.

## [2026-07-08] ingest: Compiling with Continuations and LLVM

- source: https://arxiv.org/pdf/1805.08842 (converter: docling, arXiv PDF)
- summary: [[compiling-with-continuations-and-llvm|Compiling with Continuations and LLVM]]
- hubs touched: [[llvm|LLVM]], [[continuation-passing-style|Continuation-Passing Style]], [[standard-ml|Standard ML]], [[john-reppy|John Reppy]] (created); [[scheme|Scheme]] (existing; appended to Sources)
- images: none (PDF route; figures are code listings/diagrams, not localized)
- note: New tags: llvm, continuations, standard-ml. First author Kavon Farvardin named in prose (no entity page).

## [2026-07-08] ingest: The LLVM Compiler Infrastructure

- source: https://cacm.acm.org/federal-funding-of-academic-research/the-llvm-compiler-infrastructure/ (converter: jina)
- summary: [[the-llvm-compiler-infrastructure|The LLVM Compiler Infrastructure]]
- hubs touched: [[chris-lattner|Chris Lattner]], [[vikram-adve|Vikram Adve]], [[static-single-assignment|Static Single Assignment]] (created); [[llvm|LLVM]] (existing; enriched with origin/design/impact and appended to Sources)
- images: 1 localized to raw/assets/2026-07-08-the-llvm-compiler-infrastructure/; img-1 (LLVM architecture schematic) distilled to prose AND promoted to wiki/assets/llvm-compiler-architecture.jpg, embedded in the summary
- note: No new tags (reused llvm, language-implementation, programming-languages). Authors: Vikram Adve (1st), Chris Lattner (2nd).

## [2026-08-05] ingest: RABBIT: A Compiler for Scheme

- source: https://research.scheme.org/lambda-papers/lambda-papers-compiler-optimization.html (converter: jina)
- run: **unattended** (`ingest-inbox`, queue entry with curator note "Seminal Scheme compiler paper by co-inventor of Scheme")
- summary: [[rabbit-a-compiler-for-scheme|RABBIT: A Compiler for Scheme]]
- hubs touched: [[guy-steele|Guy L. Steele Jr.]], [[lambda-papers|Lambda Papers]], [[lambda-calculus|Lambda Calculus]], [[tail-recursion|Tail Recursion]], [[closure-conversion|Closure Conversion]] (created, all `status: provisional`); [[scheme|Scheme]], [[lisp|Lisp]], [[continuation-passing-style|Continuation-Passing Style]] (existing, left `status: reviewed`; appended to Sources and given an origin note)
- images: none (Jina route localized no content images; the source is a text transcription)
- tags minted: **none** — reused programming-languages, language-implementation, scheme, lisp, continuations
- note: source is Roger Turner's abridged CC BY-NC transcription of Steele 1978 (MIT AI-TR-474), covering the chapter "Compiler Optimization Based on Viewing LAMBDA as RENAME plus GOTO". Gerald Jay Sussman named in prose (no entity page). Titled by the dissertation's name rather than the transcription's page title.

## [2026-08-05] ingest: ORBIT: An Optimizing Compiler for Scheme

- source: https://www.ccs.neu.edu/home/shivers/cs6983/papers/kranz-diss-tr632.pdf (converter: docling)
- run: **unattended** (`ingest-inbox`, queue entry with curator note "Motivation and details of closure analysis and CPS transformation")
- summary: [[orbit-an-optimizing-compiler-for-scheme|ORBIT: An Optimizing Compiler for Scheme]]
- hubs touched: [[david-kranz|David A. Kranz]], [[escape-analysis|Escape Analysis]], [[t-programming-language|T (Programming Language)]] (created, all `status: provisional`); [[closure-conversion|Closure Conversion]], [[tail-recursion|Tail Recursion]] (existing but `provisional` from this run's earlier RABBIT ingest; enriched and appended to Sources); [[continuation-passing-style|Continuation-Passing Style]], [[scheme|Scheme]], [[lisp|Lisp]] (existing, left `status: reviewed`; appended to Sources)
- images: none (PDF route — image localization is scoped to the web/Jina route; the twin carries one `<!-- image -->` placeholder for a closure-layout diagram that was not extracted)
- tags minted: **none** — reused programming-languages, language-implementation, scheme, lisp, continuations
- note: **conversion artifacts** — docling rendered this 1988 PDF's ligatures and digits as escape sequences (`/#0C`→fi, `/#0E`→ffi, `/#2F`→/, digits prefixed by `/`). The text is systematically decodable and the summary reads through it, but the raw twin is noisy; worth a spot-check at review. Kranz builds directly on [[rabbit-a-compiler-for-scheme|RABBIT]], ingested earlier in this same run — the RABBIT ingest's new hubs were available to link, which is the sequential-processing rule working as intended.

## [2026-08-05] ingest: An Incremental Approach to Compiler Construction

- source: http://scheme2006.cs.uchicago.edu/11-ghuloum.pdf (converter: docling)
- run: **unattended** (`ingest-inbox`, queue entry with curator note "Introduces the nanopass idea of incremental compiler transformations")
- summary: [[an-incremental-approach-to-compiler-construction|An Incremental Approach to Compiler Construction]]
- hubs touched: [[abdulaziz-ghuloum|Abdulaziz Ghuloum]] (created, `status: provisional`); [[closure-conversion|Closure Conversion]], [[tail-recursion|Tail Recursion]] (provisional from earlier in this run; enriched with Ghuloum's minimal formulations and appended to Sources); [[scheme|Scheme]], [[lisp|Lisp]] (existing, left `status: reviewed`; appended to Sources)
- images: none (PDF route; the twin carries `<!-- image -->` placeholders for the tail-call frame diagram and one undecoded formula)
- tags minted: **none** — reused programming-languages, language-implementation, scheme, lisp, and education (previously used only by [[choosing-to-stay-human|Choosing to Stay Human]]; applied here for the paper's explicit CS-education framing)
- note: **the curator note does not match the source.** The note calls this the origin of "the nanopass idea," but the paper never mentions nanopass and is not about it: Ghuloum's incrementality is 24 *progressively larger source-language subsets*, each yielding a working compiler, whereas nanopass (Sarkar, Waddell, Dybvig) decomposes a single compiler into many tiny passes. The two share the Indiana/Dybvig lineage — Ghuloum thanks Dybvig and cites Waddell/Sarkar/Dybvig's "Fixing letrec" — which likely explains the association. The drafted `## Why this matters` honors the curator's interest while drawing the distinction explicitly rather than repeating the claim. **Flagged for `curate`:** confirm the framing, and consider whether nanopass warrants its own concept hub (deliberately not minted here, since no ingested source covers it).

## [2026-08-05] ingest: inbox run summary (1 entry parked)

- run: **unattended** (`ingest-inbox`), 4 queue entries — 3 ingested, 1 parked
- parked: http://foo.bar.baz/bad-link — 2026-08-05: capture failed, DNS could not resolve host `foo.bar.baz`. No `raw/` twin and no `wiki/` page were written; the entry is marked `- [!]` in `inbox.md` so later runs skip it. Failure isolation held: the three preceding entries were already committed and were unaffected.

## [2026-08-05] curate: first review of the unattended compiler-lineage batch

- queue drained: 12 provisional pages (3 summaries, 6 concepts, 3 entities), all from today's `ingest-inbox` run — 0 days of review debt
- **endorsed as written** (status flip only): [[rabbit-a-compiler-for-scheme|RABBIT: A Compiler for Scheme]], [[orbit-an-optimizing-compiler-for-scheme|ORBIT: An Optimizing Compiler for Scheme]], [[an-incremental-approach-to-compiler-construction|An Incremental Approach to Compiler Construction]], [[closure-conversion|Closure Conversion]], [[escape-analysis|Escape Analysis]], [[lambda-papers|Lambda Papers]], [[t-programming-language|T (Programming Language)]], [[tail-recursion|Tail Recursion]], [[david-kranz|David A. Kranz]]
- **retagged**: [[lambda-calculus|Lambda Calculus]] — dropped `formal-methods` for `language-implementation`. `formal-methods` binds the verification cluster ([[type-systems]], [[oxcaml]], [[jane-street]]); lambda calculus belongs with the compiler lineage.
- **edited then endorsed**: [[guy-steele|Guy L. Steele Jr.]] and [[abdulaziz-ghuloum|Abdulaziz Ghuloum]] — removed claims no ingested source supports (Steele's later Common Lisp/Java/Fortress work; Ghuloum's Ikarus Scheme; the characterization of Dybvig's group as "behind the nanopass framework"). Retained what the Ghuloum paper does support: its acknowledgment of R. Kent Dybvig and its citation of [[chez-scheme|Chez Scheme]]'s storage management.
- **merged**: none. [[escape-analysis|Escape Analysis]] was considered for folding into [[closure-conversion|Closure Conversion]] and kept separate — distinct named concepts in the literature, accurate cross-references.
- **rejected**: none. No page in the queue warranted deletion.
- tags minted by the ingest run: **none** — independently verified; every tag on every queued page already appeared on a reviewed page, so no deferred tag approval was outstanding.
- hub clustering: the 9 new hubs were checked against all 52 existing hubs for casing, punctuation, name-form, abbreviation, and plural variants — no near-duplicates. Sequential ingest meant ORBIT and Ghuloum linked the hubs RABBIT created rather than minting variants.
- curator decision on [[an-incremental-approach-to-compiler-construction|Ghuloum]]: the drafted commentary's correction of the inbox note (which had attributed nanopass to the paper) was confirmed and stands.
- noted, not repaired (structural — `lint`'s domain): wikilinks broken across line wraps in [[chez-scheme]], [[racket]], [[matthew-flatt]], [[chloe-kim]], and [[ethan-mollick]].

## [2026-08-05] ingest: Lambda, the Ultimate Label: A Simple Optimizing Compiler for Scheme

- source: https://3e8.org/pub/scheme/doc/lisp-pointers/v7i3/p128-clinger.pdf — Clinger & Hansen, LISP Pointers VII(3), LFP '94
- run: **unattended** (`ingest-inbox`); converter: docling (PDF route)
- page: [[lambda-the-ultimate-label-a-simple-optimizing-compiler-for-scheme|Lambda, the Ultimate Label: A Simple Optimizing Compiler for Scheme]] (`status: provisional`)
- hubs created: [[william-clinger|William D. Clinger]], [[lambda-lifting|Lambda Lifting]], [[larceny|Larceny]] (all `status: provisional`)
- hubs enriched, left `status: reviewed`: [[closure-conversion|Closure Conversion]] (added the lifting/conversion terminological tangle and single assignment analysis), [[tail-recursion|Tail Recursion]] (added the stack-allocation obstruction that lifting dissolves)
- hubs given a Sources backlink only, left `status: reviewed`: [[scheme]], [[lisp]], [[lambda-papers]], [[continuation-passing-style]], [[standard-ml]], [[chez-scheme]], [[escape-analysis]], [[guy-steele]]
- images: none — PDF route, so no localization. The twin carries one `<!-- formula-not-decoded -->` (the lambda-lifting flow equation) and several OCR-garbled code figures; nothing distilled from figures, nothing promoted to `wiki/assets/`
- tags minted: **none** — reused programming-languages, language-implementation, scheme, lisp, and continuations
- hub not minted: no page for Lars Thomas Hansen (co-author). [[david-kranz]] has a hub because his dissertation is itself an ingested source; Hansen's M.S. thesis is only cited. Flagged for `curate` if the asymmetry looks wrong.
- judgment call flagged for `curate`: **`larceny` was minted as a `concept`, not an `entity`.** It is a software implementation, and the corpus files those as concepts ([[chez-scheme]], [[racket]], [[janet]]), so this follows precedent — but the taxonomy has no clean slot for "a piece of software," and this is the third page to land on that seam.
- deliberately not linked: [[static-single-assignment]]. Twobit's *single assignment analysis* is a first-order closure analysis, not SSA form; the names collide but the techniques do not.

## [2026-08-05] ingest: Western Sahara

- source: https://en.wikipedia.org/wiki/Western_Sahara
- run: **unattended** (`ingest-inbox`); converter: jina (web route)
- page: [[western-sahara|Western Sahara]] (`status: provisional`)
- hubs created: **none** — deliberate. The source is topically disjoint from the corpus, so any hub it warranted (Morocco, Polisario Front, the UN) would be a single-source island, and rejecting the page would then strand them. The page is an intentional disconnected leaf; that isolation is the honest record of its relationship to the corpus.
- hubs touched: none
- images: 25 candidates, **0 kept** — every Wikimedia URL returned 403 to the downloader, so all image links remain remote in the twin per the tolerate-failure rule. Nothing distilled from figures, nothing promoted to `wiki/assets/`.
- tags minted: **`geopolitics`** — one new tag, flagged here for deferred approval. Nothing in the existing vocabulary (which is entirely programming-languages, ML, data, and knowledge-management) fits this source even loosely. If the page is rejected, this tag should go with it; `curate` should not let it survive as orphan vocabulary.
- curator note: "A link to test reject because it doesn't match the subject matter of this wiki." The note states the entry is a review-path test, and the drafted `## Why this matters` preserves that reason rather than inventing a topical justification.
- **not refused at capture, deliberately.** The twin is a complete 564-line article across 28 sections — plausible by every 2c criterion (not thin, not a paywall or error stub). Subject-matter fit is not a capture-refusal criterion; it is a curation judgment, so the page was written and left provisional for `curate` to reject.
- expected `lint` interaction: this page has no outbound wikilinks and no hub links to it, so it will surface as an orphan. That is a genuine structural observation, not a false positive from `status: provisional`.

## [2026-08-05] lint: repair five line-wrapped wikilinks

- scope: whole corpus (90 knowledge pages: 21 summary, 21 entity, 47 concept, 1 analysis)
- fixed (mechanical, unambiguous targets): five `[[wikilinks]]` broken by line wrapping, rewrapped so each sits on one line — [[chez-scheme]] and [[racket]] and [[matthew-flatt]] (all → [[porting-racket-to-chez-scheme]]), [[chloe-kim]] (→ [[model-context-protocol]]), [[ethan-mollick]] (→ [[cognitive-surrender]]). These were noted but deliberately not repaired by the 2026-08-05 `curate` run, which correctly treated them as lint's domain.
- clean on every other check: front-matter and required fields, type/folder mapping, `raw:` pointers (21/21 resolve), summary and analysis body sections, index completeness/staleness/grouping, log entry format.
- **provisional pages produced zero defects.** The five `status: provisional` pages from today's two ingest runs are not treated as defects, per `CLAUDE.md`.
- no tag merges: the one cluster surfaced (`llm` ×2 vs `llm-agents` ×11) was judged a real distinction, not a duplicate, and left alone. `geopolitics` ×1 is newly minted and belongs to `curate`, not lint.
- advisory, not repaired: [[western-sahara]] is an orphan (no inbound links) — the intended consequence of an ingest decision to mint no hubs for an off-topic source; it resolves when `curate` rejects the page.
- coverage gaps noted for a future `CLAUDE.md` edit, not acted on: (1) hub body shape is conventional but unenforced — 63 of 68 hubs use `## Notes` + `## Sources`, five use `## Sources` alone; (2) `CLAUDE.md` calls unreferenced `raw/assets/` a lint concern but no check implements it (13 files across three twin directories today); (3) `![[asset]]` embeds resolve against `wiki/assets/` rather than page slugs, an unmodeled link class that makes a naive checker report three false positives.

## [2026-08-05] curate: endorse the Twobit batch, reject the off-topic test page

- queue drained: 5 provisional pages (2 summary, 2 concept, 1 entity), all from today's two `ingest-inbox` runs — 0 days of review debt
- **endorsed as written** (status flip only, no body edits): [[lambda-the-ultimate-label-a-simple-optimizing-compiler-for-scheme|Lambda, the Ultimate Label: A Simple Optimizing Compiler for Scheme]], [[william-clinger|William D. Clinger]], [[larceny|Larceny]], [[lambda-lifting|Lambda Lifting]]
- **merged**: none. [[lambda-lifting|Lambda Lifting]] was considered for folding into [[closure-conversion|Closure Conversion]] — the page itself notes the two name largely the same transformation — and deliberately kept separate, following the precedent set when [[escape-analysis|Escape Analysis]] was kept out of the same hub. Clinger's actual contribution is that the two differ in how *global* the flow equation is; collapsing them would erase the distinction the source exists to draw.
- **rejected**: `western-sahara` — source https://en.wikipedia.org/wiki/Western_Sahara. Rejected as off-topic: a substantive encyclopedia article with no relation to this corpus's subject matter, queued by the curator explicitly to exercise the review path ("A link to test reject because it doesn't match the subject matter of this wiki"). Removed the page and its `index.md` entry. No hub backlinks to strip and no hubs orphaned — the ingest deliberately minted none. No `wiki/assets/` copy existed. **The `raw/` twin `raw/2026-08-05-western-sahara.md` (161 KB) is retained**, immutable, so the rejection is reversible without refetching.
- **tag redirect**: `geopolitics` — minted by that ingest for deferred approval — was not approved and left the corpus with the page. Zero pages now carry it.
- classification noted, not changed: `larceny` is filed as a `concept` rather than an `entity`, following `chez-scheme` / `racket` / `janet`. The taxonomy has no slot for "a piece of software"; this is the third page on that seam and is a `CLAUDE.md` question, not a per-page one.
- known consequence of rejection: the two earlier `wiki/log.md` entries that cite the rejected page now contain unresolvable `[[western-sahara]]` links. Log entries are append-only and are never rewritten, so these are left as-is; they are historical record, not live citations.

## [2026-08-05] ingest: A Tractable Native-Code Scheme System

- source: https://www.deinprogramm.de/sperber/papers/tractable-native-code-scheme-system.pdf — Gasbichler, Kelsey & Sperber
- run: **unattended** (`ingest-inbox`); converter: docling (PDF route)
- page: [[a-tractable-native-code-scheme-system|A Tractable Native-Code Scheme System]] (`status: provisional`)
- hubs created: [[richard-kelsey|Richard Kelsey]], [[scheme-48|Scheme 48]] (both `status: provisional`)
- hubs enriched, left `status: reviewed`: [[david-kranz|David A. Kranz]] and [[t-programming-language|T (Programming Language)]] — both already named Kelsey in plain prose; the mentions are now links, so the new entity hub is reachable from the existing T/ORBIT cluster rather than hanging off this one summary
- hubs given a Sources backlink only, left `status: reviewed`: [[scheme]], [[lisp]], [[continuation-passing-style]], [[tail-recursion]]
- images: none — PDF route. The twin carries `<!-- image -->` placeholders for Figures 1–3 (the architecture diagram and both benchmark charts); the benchmark numbers are distilled into prose from the surrounding text, and nothing was promoted to `wiki/assets/`.
- tags minted: **none** — reused programming-languages, language-implementation, scheme, lisp, and continuations
- hub not minted: no pages for Martin Gasbichler (first author) or Michael Sperber, following the precedent set for Lars Thomas Hansen — a co-author with no separately ingested source gets prose, not a hub. [[richard-kelsey|Kelsey]] is the exception because ORBIT is already in the corpus, so his hub aggregates two sources on creation.
- flagged for `curate`: this paper **contradicts** [[lambda-the-ultimate-label-a-simple-optimizing-compiler-for-scheme|Clinger's]] preference for direct style over CPS. Both arguments come from working compilers and the summary presents them as an open disagreement rather than resolving it; confirm that framing.

## [2026-08-05] ingest: Hygienic Macro Technology

- source: https://dl.acm.org/doi/pdf/10.1145/3386330 — Clinger & Wand, HOPL IV; shepherd Guy L. Steele Jr.
- run: **unattended** (`ingest-inbox`); converter: docling (this ACM URL served a real PDF, unlike the two `dl.acm.org` links parked earlier in this run)
- page: [[hygienic-macro-technology|Hygienic Macro Technology]] (`status: provisional`)
- hubs created: [[hygienic-macros|Hygienic Macros]], [[mitchell-wand|Mitchell Wand]] (both `status: provisional`)
- hub **corrected**, left `status: reviewed`: [[william-clinger|William D. Clinger]] — his page asserted that his macro work was "not itself an ingested source," which this paper falsifies. Replaced with his role in the hygiene story (Macros That Work, the R4RS `syntax-rules` appendix, and his own record of the strong-hygiene claim being broken). This is a factual correction to a `reviewed` page, not a routine backlink; flagged for `curate` to confirm.
- hubs given a Sources backlink only, left `status: reviewed`: [[scheme]], [[lisp]], [[racket]], [[language-oriented-programming]], [[lambda-calculus]], [[guy-steele]]
- images: none kept — PDF route, no localization. The twin carries `<!-- formula-not-decoded -->` for the universal-elimination rule and several OCR-mangled code samples (`/quotedblVar` for quote characters). Nothing promoted to `wiki/assets/`.
- tags minted: **`macros`** — one new tag, flagged for deferred approval. Sixteen existing pages discuss macros with no tag for it; the nearest existing vocabulary (`language-oriented-programming`, `domain-specific-languages`) names things macros *enable* rather than the mechanism. If approved, it likely wants back-applying to the Janet, Racket, and Lisp pages — a corpus-wide retag that is `lint`'s job, not this ingest's.
- hub not minted: no page for Eugene Kohlbecker, whose algorithm and dissertation carry section 4 — one source, no prior corpus presence, same rule applied to Gasbichler and Sperber earlier in this run. Reconsider if a second source covers him.

## [2026-08-05] ingest: inbox run summary (3 entries parked)

- run: **unattended** (`ingest-inbox`), 5 queue entries — 2 ingested, 3 parked. Failure isolation held: the parked entries sat between the two successes and neither aborted the run nor affected committed work.
- ingested: [[a-tractable-native-code-scheme-system|A Tractable Native-Code Scheme System]]; [[hygienic-macro-technology|Hygienic Macro Technology]]
- parked, all three for **capture** reasons rather than content judgment — no `wiki/` page was written for any of them, and each twin is retained under `raw/` as the evidence:
  - `https://dl.acm.org/doi/epdf/10.1145/1159803.1159805` — Cloudflare bot check ("Performing security verification"), no article content.
  - `https://dl.acm.org/doi/epdf/10.1145/2544174.2500618` — ACM JavaScript reader shell, only a "Loading publication (376.9 KB)" stub. Title resolves to Keep & Dybvig's nanopass framework paper (ICFP 2013).
  - `https://link.springer.com/content/pdf/10.1023/A:1010016816429.pdf` — Springer returned only the bibliography, 47 references with no abstract or body. Paper is Clinger, Hartheimer & Ost, "Implementation Strategies for First-Class Continuations" (HOSC 1999).
- **pattern worth acting on:** `dl.acm.org/doi/epdf/...` is a viewer URL and does not yield content, while `dl.acm.org/doi/pdf/...` served a real PDF and ingested cleanly. Prefer the `/doi/pdf/` form, or a direct author-hosted copy, when queueing ACM links. All three parked papers are cited by sources already in the corpus and are worth retrying from another host.

## [2026-08-05] ingest: The Development of Chez Scheme

- source: https://doi.org/10.1145/1159803.1159805 — Dybvig, ICFP 2006
- run: **unattended** (`ingest-inbox`); converter: docling
- **captured from a local file, not the network.** The curator downloaded the PDF after the URL route was parked earlier today; the queue entry was `inbox-files/1159803.1159805.pdf` (gitignored, not committed). The immutable twin records `source: inbox-files/1159803.1159805.pdf` because that is where conversion actually read from; the summary's `source:` is set to the canonical DOI, which is the paper's durable identity. Originally parked as `https://dl.acm.org/doi/epdf/10.1145/1159803.1159805` (Cloudflare bot check); that entry stays `- [!]` and was not retried.
- page: [[the-development-of-chez-scheme|The Development of Chez Scheme]] (`status: provisional`)
- hubs created: [[r-kent-dybvig|R. Kent Dybvig]] (`status: provisional`) — overdue: four existing pages named him in plain prose before he had one
- hubs enriched, left `status: reviewed`: [[matthew-flatt|Matthew Flatt]] and [[abdulaziz-ghuloum|Abdulaziz Ghuloum]] — their existing plain-text mentions of Dybvig are now links
- hubs given a Sources backlink only, left `status: reviewed`: [[chez-scheme]], [[scheme]], [[lisp]], [[continuation-passing-style]], [[tail-recursion]], [[closure-conversion]], [[hygienic-macros]]
- images: none — PDF route. The twin's version-highlight tables carry OCR-mangled glyph runs where the original used a code font (`/CT/DC/D8/CT/D2/CS/B9/D7/DD/D2/D8/CP/DC` for `extend-syntax`); identifiers were recovered from context and prose, not transcribed from those runs. Nothing promoted to `wiki/assets/`.
- tags minted: **none** — reused programming-languages, language-implementation, scheme, lisp, chez-scheme, and continuations

## [2026-08-05] ingest: A Nanopass Framework for Commercial Compiler Development

- source: https://doi.org/10.1145/2544174.2500618 — Keep & Dybvig, ICFP 2013
- run: **unattended** (`ingest-inbox`); converter: docling
- **captured from a local file.** Queue entry was `inbox-files/2544174.2500618.pdf` (gitignored). The twin records that local path; the summary's `source:` is the canonical DOI. Originally parked as `https://dl.acm.org/doi/epdf/10.1145/2544174.2500618` (ACM JS reader shell); that entry stays `- [!]`.
- page: [[a-nanopass-framework-for-commercial-compiler-development|A Nanopass Framework for Commercial Compiler Development]] (`status: provisional`)
- hubs created: [[nanopass|Nanopass]] (`status: provisional`) — **this resolves a decision the 2026-08-05 `curate` run deferred.** That run declined to mint a nanopass hub because no ingested source covered it, only inference from Ghuloum's citations. A source now does, so the hub is minted on evidence, and it states the Ghuloum-vs-nanopass distinction from the inside.
- hubs given a Sources backlink only, left `status: reviewed`: [[chez-scheme]], [[scheme]], [[lisp]], [[domain-specific-language]], [[closure-conversion]], and [[r-kent-dybvig]] (provisional, created earlier in this run)
- **deliberately not edited:** [[an-incremental-approach-to-compiler-construction|Ghuloum's summary]] discusses nanopass in prose and now has a hub it could link to, but `CLAUDE.md` says a summary is written once at ingest. The connection is made from the [[nanopass]] hub instead, which links out to Ghuloum. Flagged for `curate` in case the reverse link is wanted.
- images: none — PDF route; the paper's tables were captured as Markdown tables and their numbers distilled into prose. Nothing promoted to `wiki/assets/`.
- tags minted: **none** — reused programming-languages, language-implementation, scheme, lisp, chez-scheme, and domain-specific-languages
- hub not minted: no page for Andrew Keep (first author) — one source, no prior corpus presence, same rule applied to Hansen, Gasbichler, Sperber, and Kohlbecker.

## [2026-08-05] ingest: Implementation Strategies for First-Class Continuations

- source: https://doi.org/10.1023/A:1010016816429 — Clinger, Hartheimer & Ost, HOSC 1999
- run: **unattended** (`ingest-inbox`); converter: docling
- **captured from a local file.** Queue entry was `inbox-files/A_1010016816429.pdf` (gitignored). The twin records that local path; the summary's `source:` is the canonical DOI. Originally parked as the Springer PDF URL, which returned only the 47-item bibliography; that entry stays `- [!]`. The full text is 824 lines, so the local copy is genuinely a different capture, not a retry of the same bytes.
- page: [[implementation-strategies-for-first-class-continuations|Implementation Strategies for First-Class Continuations]] (`status: provisional`)
- hubs created: [[first-class-continuations|First-Class Continuations]] (`status: provisional`) — distinct from the existing [[continuation-passing-style]] hub: CPS is a compilation technique, first-class continuations are a language feature, and a compiler can have either without the other. The new hub says so explicitly to keep them from collapsing.
- hub **corrected**, left `status: reviewed`: [[william-clinger|William D. Clinger]] — for the second time today his page asserted that a body of his work was "not itself an ingested source," this time the continuation-strategies work, and this paper falsifies it. Replaced with his actual role. **Pattern worth noting at review:** writing "not an ingested source" onto an entity hub bakes in a claim about the corpus that later ingests keep invalidating; better phrasing would name the work without asserting its absence.
- hubs given a Sources backlink only, left `status: reviewed` (or provisional where created earlier in this run): [[continuation-passing-style]], [[scheme]], [[lisp]], [[chez-scheme]], [[larceny]], [[scheme-48]], [[tail-recursion]], [[r-kent-dybvig]]
- images: none — PDF route; the twin opens with one undecoded `<!-- image -->`. Nothing promoted to `wiki/assets/`.
- tags minted: **none** — reused programming-languages, language-implementation, scheme, lisp, and continuations. Considered and rejected `smalltalk`: the paper covers Smalltalk-80 contexts substantially, but a tag used by one page for a secondary topic is not worth the vocabulary.

## [2026-08-05] ingest: inbox run summary (3 local-file recoveries)

- run: **unattended** (`ingest-inbox`), 3 queue entries — 3 ingested, 0 parked. All three are the papers whose URL captures were parked earlier today; the curator downloaded the PDFs and queued them as local paths in a gitignored `inbox-files/` directory.
- ingested: [[the-development-of-chez-scheme|The Development of Chez Scheme]]; [[a-nanopass-framework-for-commercial-compiler-development|A Nanopass Framework for Commercial Compiler Development]]; [[implementation-strategies-for-first-class-continuations|Implementation Strategies for First-Class Continuations]]
- **`source:` convention used here.** Each summary's `source:` is the canonical DOI, not the local file path, because the DOI is the paper's durable identity and a path under a gitignored directory means nothing to anyone else. The immutable twins record the local paths, which is what conversion actually read. The earlier `- [!]` entries for the three URLs were left untouched and not retried, so the inbox now shows both the failed URL attempt and the successful local one for each paper — the intended record.
- hubs created across the run: [[r-kent-dybvig|R. Kent Dybvig]], [[nanopass|Nanopass]], [[first-class-continuations|First-Class Continuations]] (all `status: provisional`)
- tags minted: **none** across all three
- two follow-ups for `curate`, both already noted in the per-entry log entries: the [[william-clinger|Clinger]] hub needed a second factual correction of the same kind in one day (an "is not an ingested source" claim invalidated by a later ingest), and [[an-incremental-approach-to-compiler-construction|Ghuloum's summary]] was deliberately left unedited despite now having a [[nanopass]] hub it could cite.

## [2026-08-05] ingest: Representing Control in the Presence of First-Class Continuations

- run: **unattended** (`ingest-inbox`), 1 queue entry — 1 ingested, 0 parked.
- source: `https://doi.org/10.1145/93548.93554` (Hieb, Dybvig & Bruggeman, PLDI 1990), captured from the local file `inbox-files/93548.93554.pdf` via **docling**. `source:` records the DOI rather than the local path, following the convention set by the earlier local-file recoveries: the DOI is the paper's durable identity and the twin records the path conversion actually read.
- pages: [[representing-control-in-the-presence-of-first-class-continuations|Representing Control in the Presence of First-Class Continuations]] (`status: provisional`); hub created: [[robert-hieb|Robert Hieb]] (`status: provisional`).
- hubs given a Sources backlink only, left as they were: [[first-class-continuations]] (provisional, and its Hieb-Dybvig-Bruggeman bullet now cites this primary source), [[chez-scheme]], [[scheme]], [[tail-recursion]], [[r-kent-dybvig]], [[william-clinger]].
- tags minted: **none** — reused programming-languages, language-implementation, scheme, lisp, chez-scheme, and continuations.
- images: none localized — PDF route. The twin carries eight undecoded `<!-- image -->` placeholders whose captions survive as text (the heap, stack, and segmented-stack models; capture; reinstatement; splitting; backwards stack walking; the `esp` reserve). Each was distilled into `## Summary` as prose from its caption; nothing promoted to `wiki/assets/`, since the captions carry the mechanism and the figures themselves were not decoded.
- **gap noticed while authoring, recorded here rather than on a page:** Carl Bruggeman, the third author, has no hub — one appearance in the corpus did not warrant minting one, so he is named in plain prose on the summary instead. Likewise the paper's Danvy, Appel, McDermott, and Bartley–Jensen references are named without links; no ingested source covers them, and per the corpus-independence convention that observation belongs in this entry and not in a knowledge page. Also worth a `curate` eye: this paper and [[implementation-strategies-for-first-class-continuations|Clinger, Hartheimer & Ost]] are opposing positions on the same question, and the summaries now cross-reference each other as such.

## [2026-08-05] ingest: Lightweight Closure Conversion

- run: **unattended** (`ingest-inbox`), scoped to the one PostScript entry — 1 ingested, 0 parked. The three PDF entries queued earlier remain `- [ ]` and were deliberately left for a later run.
- source: `https://www.ccs.neu.edu/home/wand/papers/steckler-wand-97.ps` (Steckler & Wand, TOPLAS 19(1), January 1997), converter **`ghostscript+docling`** — the first source captured through the new two-stage PostScript route, which is what this run was verifying.
- pages: [[lightweight-closure-conversion|Lightweight Closure Conversion]] (`status: provisional`); hub created: [[paul-steckler|Paul A. Steckler]] (`status: provisional`).
- hubs given a Sources backlink, left as they were: [[closure-conversion]] and [[mitchell-wand]] (both gained a warranted note, since each previously flagged this paper's usage as a terminological hazard without a source for it), plus [[lambda-lifting]], [[escape-analysis]], [[david-kranz]], [[continuation-passing-style]].
- tags minted: **none** — reused programming-languages, language-implementation, scheme, and program-verification.
- images: none — no localization on this route. The twin carries several `<!-- formula-not-decoded -->` markers where the paper's inference rules and lambda terms sit; those were read for sense and distilled as prose, and nothing was promoted to `wiki/assets/`.
- **ligature artifacts, recorded so a later reader does not mistake them for a broken capture:** this twin is heavily artifacted — every punctuation mark gains a `/`, digits appear as `/1/9/9/6`, and `fi`/`fl` ligatures collapse to `/`, so "justified" reads as "justi/ed" and "flow" as "/ow". It is a font-encoding artifact of 1997 dvips output, the text is legible throughout, and `raw/` is immutable so it stays. Authored from normally.
- **gap noticed while authoring, recorded here rather than on a page:** the paper's comparison to Shivers' 0CFA/1CFA, Sestoft's original closure analysis, and Palsberg & Schwartzbach is taken on its own account — no ingested source covers control-flow analysis directly, so those names are given without links. Same for Appel & Jim's closure-passing style, which is queued in `inbox.md` but not yet ingested; when it lands, this summary and [[closure-conversion]] both have a place for it.

## [2026-08-05] ingest: Continuation-Passing, Closure-Passing Style

- run: **unattended** (`ingest-inbox`), draining the three queued PDF entries — this is entry 1 of 3.
- source: `https://www.cs.princeton.edu/~appel/papers/cpcps.pdf` (Appel & Jim, POPL 1989, read as Princeton TR CS-TR-183-88), converter **docling**. Clean capture, 35,767 bytes.
- pages: [[continuation-passing-closure-passing-style|Continuation-Passing, Closure-Passing Style]] (`status: provisional`); hub created: [[andrew-appel|Andrew W. Appel]] (`status: provisional`).
- hubs given a Sources backlink: [[continuation-passing-style]], [[closure-conversion]], [[lambda-lifting]], [[standard-ml]], [[first-class-continuations]], [[chez-scheme]], [[david-kranz]], and [[nanopass]] — the last gained a warranted note, since this paper makes the decomposition argument in 1988 against ORBIT's single tangled back end, which reframes nanopass as a restatement with better evidence rather than a new principle.
- tags minted: **none** — reused programming-languages, language-implementation, standard-ml, and continuations.
- images: none — PDF route, no localization; the twin carries a handful of undecoded `/ru` and `/br` rule-and-break artifacts from the 1988 ditroff source, which were ignored as noise rather than distilled.
- **hub deliberately not minted:** Trevor Jim, the second author, has one appearance here and no separate line of work in view, so he is named in plain prose on the summary instead. Revisit if another of his papers lands.
- **gap noticed while authoring, recorded here rather than on a page:** the paper credits the Categorical Abstract Machine for the extra-arguments treatment of known functions and cites Appel's own garbage-collection work for the cheap-collection premise; no ingested source covers either, so both are named without links.

## [2026-08-05] ingest: Optimizing Closures in O(0) Time

- run: **unattended** (`ingest-inbox`), entry 2 of 3 in this drain.
- source: `https://andykeep.com/pubs/scheme-12a.pdf` (Keep, Hearn & Dybvig, Scheme Workshop 2012), converter **docling**. 28,061 bytes.
- pages: [[optimizing-closures-in-o-0-time|Optimizing Closures in O(0) Time]] (`status: provisional`). No hub created.
- hubs given a Sources backlink: [[closure-conversion]], [[lambda-lifting]], [[chez-scheme]], [[escape-analysis]], [[r-kent-dybvig]], [[nanopass]], [[andrew-appel]].
- tags minted: **none** — reused programming-languages, language-implementation, scheme, chez-scheme.
- images: none promoted. The twin carries three `<!-- image -->` placeholders for the closure-layout diagrams (a self-reference in `f`'s closure; mutual references for `even?`/`odd?`; the same with `z` free in `even?`). Their captions carry the point and the surrounding prose states it, so all three were distilled to prose and none promoted to `wiki/assets/`.
- **twin artifacts, distinct from the ligature case:** this preprint's PDF was built with unresolved LaTeX references, so citations appear as `[ ? ]`, cross-references as `Section ??`, and several bibliography entries leak raw BibTeX keys (`steckler:lightweight`, `kranz:orbit`, `Shao:2000`, `appelCompilingWithContinuationsCh10`). The keys are informative rather than damaging — they name the works — and the prose is fully intact, so this was authored from normally. The source also contains its own typos (`ful R6RS`, `starndard`, `optimziation`), which are the preprint's, not the converter's.
- **hubs deliberately not minted:** Andrew W. Keep and Alex Hearn. Keep is now second-authored across two ingested sources (this and the nanopass framework paper) and is a plausible hub on the next mention; Hearn has one appearance. Both are named in plain prose for now.
- **gap noticed while authoring, recorded here rather than on a page:** the related-work section leans on Serrano's control-flow-analysis closure optimization, Shao & Appel's nested closure representation, Fradet and Le Métayer on lazy-language closures, and a Scala closure-elimination paper. No ingested source covers any of them; Shao & Appel is the nearest miss, since its safe-for-space successor is the next entry in this same run.

## [2026-08-05] ingest: Closure Conversion Is Safe for Space

- run: **unattended** (`ingest-inbox`), entry 3 of 3 — this drain is complete.
- source: `https://www.cs.princeton.edu/~appel/papers/safe-closure.pdf` (Paraskevopoulou & Appel, ICFP 2019, PACMPL 3 art. 83), converter **docling**. 98,144 bytes, clean capture.
- pages: [[closure-conversion-is-safe-for-space|Closure Conversion Is Safe for Space]] (`status: provisional`); hubs created: [[safe-for-space|Safe for Space]] (concept) and [[zoe-paraskevopoulou|Zoe Paraskevopoulou]] (entity), both `status: provisional`.
- **why a `safe-for-space` concept hub was warranted:** the property was already discussed by two ingested sources before this one — Appel & Jim's 1988 remark that linked closures retain what flat ones release, and Chez's never-do-harm constraint — so the hub has understanding to aggregate across sources rather than restating a single paper. It is linked from both of those summaries, from [[closure-conversion]], and from [[chez-scheme]].
- hubs given a Sources backlink: [[closure-conversion]], [[andrew-appel]], [[formal-methods]], [[continuation-passing-style]].
- tags minted: **none** — reused programming-languages, language-implementation, formal-methods, program-verification.
- images: none promoted; the twin has one `<!-- image -->` placeholder on the title page (a logo/badge), which carries nothing and was dropped rather than distilled.
- **hub deliberately not minted:** Coq / CertiCoq. The paper is *about* closure conversion and uses Coq as its tool, so a proof-assistant hub would be minted off a passing mention. Worth revisiting if a source on Coq or verified compilation itself lands.
- **gap noticed while authoring, recorded here rather than on a page:** the paper's framework rests on work no ingested source covers — Minamide's space-preservation proof for the CPS transformation, Shao & Appel's safe-for-space closure conversion (1994, 2000), CompCert, and the step-indexed logical-relation literature. Shao & Appel 1994 is a known miss: it was queued earlier today and could not be captured, because its PostScript uses bitmap fonts that leave no recoverable text layer.

## [2026-08-05] curate: full queue drained (22 pages)

- run: reviewed the whole provisional queue as derived from disk — 22 pages (10 `summary`, 7 `entity`, 5 `concept`), all created 2026-08-05 by the day's four `ingest-inbox` runs. Queue is now empty.
- **endorsed, 18 pages unchanged apart from `status`:** [[a-tractable-native-code-scheme-system]], [[the-development-of-chez-scheme]], [[a-nanopass-framework-for-commercial-compiler-development]], [[implementation-strategies-for-first-class-continuations]], [[representing-control-in-the-presence-of-first-class-continuations]], [[lightweight-closure-conversion]], [[continuation-passing-closure-passing-style]], [[optimizing-closures-in-o-0-time]], [[closure-conversion-is-safe-for-space]], [[first-class-continuations]], [[hygienic-macros]], [[safe-for-space]], [[scheme-48]], [[andrew-appel]], [[mitchell-wand]], [[paul-steckler]], [[robert-hieb]], [[zoe-paraskevopoulou]].
- **edit-then-endorse, 4 pages:** stale-prose corrections applied before endorsement.
  - [[r-kent-dybvig]] — "beyond his own paper" was falsified by later ingests (four of his papers are now here); now reads "beyond the papers he wrote himself". This is the corpus-independence failure mode exactly: true when written, overturned by a later run.
  - [[richard-kelsey]] — "spans two of this wiki's compiler clusters" was a corpus-scoped count that a third Kelsey work would falsify; the count is dropped.
  - [[nanopass]] — removed "This wiki initially recorded the distinction from the outside, before any nanopass source was ingested." Editorial: it survives the falsifiability test as a historical statement, but it is wiki-process trivia on a knowledge page.
  - [[hygienic-macro-technology]] — "a figure the corpus just added" / "entered this wiki hours ago" decayed with the clock; rephrased to time-independent wording. Narrow summary correction only; the distillation was not touched.
- **judged conformant, no action:** the "sits in this wiki's collection of Scheme implementations" phrasing on [[scheme-48]] and the "strategies this wiki's systems actually use" heading on [[first-class-continuations]]. Both are sibling orientation, which is the case the convention exists to protect.
- **tags:** none minted by any of the day's runs, so no approval or redirect was needed. The corpus's three singleton tags (`context-window`, `pymc`, `spatial-statistics`) all sit on older reviewed pages and were left alone.
- **merges:** none. Hub clustering found no near-duplicates — no normalized slug collisions, no shared surnames, and the token overlaps (`chez-scheme`/`scheme-48`/`scheme`, `lambda-calculus`/`lambda-lifting`/`lambda-papers`) are distinct subjects.
- **rejections:** none.
- **figures:** none to review — nothing was promoted to `wiki/assets/` by any of the day's runs.
- **kept deliberately, flagged at review:** the three single-source person hubs `paul-steckler`, `robert-hieb`, and `zoe-paraskevopoulou`, each with one source and one inbound link. Endorsed on the grounds that a single-source hub is permitted, each lead carries a second line of work, and adjacent papers are likely to cite them.
- **noted for the curator, not acted on:** on four of the endorsed summaries — [[continuation-passing-closure-passing-style]], [[optimizing-closures-in-o-0-time]], [[closure-conversion-is-safe-for-space]], [[lightweight-closure-conversion]] — the `## Why this matters` prose is machine-drafted from a machine-drafted inbox note, so endorsement here means the curator accepted the LLM's framing of significance rather than supplying their own. Their assertive readings (Chez "rejecting the enthusiasm" for lambda lifting; Appel & Jim reframing the nanopass chronology) are the places to look first if any of these pages later reads wrong.

## [2026-10-31] ingest: Lessons Learned Implementing Common Lisp with LLVM

- source: `https://www.youtube.com/watch?v=mbdXeRBbgDM` (Christian Schafmeister, 2018 LLVM Developers' Meeting), converter **youtube**. First ingest through the YouTube transcript route.
- transcript: **auto-generated** English, 9 chapters, about 4,700 words. Proper nouns were garbled and corrected while authoring: "Christian Shah fly sir" to Schafmeister (from the title), "sequel"/"can do" to Clasp/CANDO (description, chapter heading), and "Robert strand", "cleaver", "b-class", "steel bank", "mehdi meanie" to Robert Strandh, Cleavir, bclasp, SBCL, Mehdi Amini. The Strandh/Cleavir/SBCL readings are confirmed by the authored captions of the 2015 Clasp talk ingested in the same session.
- left out on purpose: the speaker credits the energy-efficiency-of-programming-languages paper to Google; that attribution was not repeated.
- pages: [[lessons-learned-implementing-common-lisp-with-llvm]] (`status: reviewed`); hubs created: [[clasp]] (concept), [[christian-schafmeister]] (entity). Sources backlinks added to [[llvm]], [[lisp]], [[python]].
- tags minted: none.
- interactive: filed by the curator with the other two Clasp sources below.

## [2026-10-31] ingest: Improving the Clasp Programming Experience

- source: `https://drmeister.wordpress.com/2016/01/29/improving-the-clasp-programming-experience/`, converter **jina**. No images.
- the twin does not name its author; attributed to Christian Schafmeister as the `drmeister` blog, consistent with the two talks.
- pages: [[improving-the-clasp-programming-experience]] (`status: reviewed`); linked from [[clasp]], [[christian-schafmeister]], [[lisp]], [[python]].
- tags minted: none.

## [2026-10-31] ingest: Clasp: Common Lisp Using LLVM and C++ for Molecular Metaprogramming

- source: `https://www.youtube.com/watch?v=8X69_42Mj-g` (Christian Schafmeister, Google Tech Talk, 2015-06-09), converter **youtube**. Transcript **authored** English, 20 chapters, about 9,600 words.
- pages: [[clasp-common-lisp-using-llvm-and-c-for-molecular-metaprogramming]] (`status: reviewed`); linked from [[clasp]], [[christian-schafmeister]], [[llvm]], [[lisp]], [[python]], [[escape-analysis]].
- tags minted: none.
- **hubs deliberately not minted:** Common Lisp (kept inside [[lisp]]), Robert Strandh, Cleavir/SICL, ECL, and the Memory Pool System. Each is named in prose only; worth revisiting if a source centered on one of them lands.

## [2026-10-31] ingest: Composable and Compilable Macros: You Want It When?

- run: **unattended** (`ingest-inbox`), entry 1 of 14 queued for the separate-compilation and standalone-executables analysis.
- source: `https://users.cs.utah.edu/plt/publications/macromod.pdf` (Flatt, ICFP 2002), converter **docling**. About 10,500 words, clean capture.
- pages: [[composable-and-compilable-macros]] (`status: provisional`); hub created: [[separate-compilation]] (concept, `status: provisional`), minted as the shared hub for this batch. Backlinks added to [[matthew-flatt]], [[racket]], [[hygienic-macros]], [[scheme-48]].
- tags minted: none (reused `macros`, `scheme`, `racket`, `language-implementation`, `programming-languages`).
- images: none promoted; one `<!-- image -->` placeholder (Figure 1, module diagram) is described in prose by the paper itself.
- **gap noticed:** the paper's related work leans on Queinnec's language-tower protocol, Curtis and Rauen's Scheme module system, and Waddell and Dybvig's Chez modules. The last was queued in this same run but could not be fetched (see below).

## [2026-10-31] ingest: Implicit Phasing for R6RS Libraries (parked)

- run: **unattended** (`ingest-inbox`), entry 2 of 14. **Parked**, nothing written.
- source: `https://legacy.cs.indiana.edu/~dyb/pubs/implicit-phasing.pdf` (Ghuloum & Dybvig, ICFP 2007).
- reason: capture failed before conversion: DNS resolution of `legacy.cs.indiana.edu` failed, while every other host in the run resolved. Likely environmental rather than a dead link; worth retrying by hand or with `/file`.

## [2026-10-31] ingest: Extending the Scope of Syntactic Abstraction (parked)

- run: **unattended** (`ingest-inbox`), entry 3 of 14. **Parked**, nothing written.
- source: `https://legacy.cs.indiana.edu/~dyb/pubs/popl99.ps.gz` (Waddell & Dybvig, POPL 1999).
- reason: same DNS failure for `legacy.cs.indiana.edu` as the previous entry. When retried, it will take the ghostscript+docling PostScript route.

## [2026-10-31] ingest: World Age in Julia: Optimizing Method Dispatch in the Presence of Eval

- run: **unattended** (`ingest-inbox`), entry 4 of 14.
- source: `https://arxiv.org/pdf/2010.07516` (Belyakova, Chung, Gelinas, Nash, Tate & Vitek, OOPSLA 2020, extended version), converter **docling**. About 19,000 words including proofs appendix; clean capture.
- pages: [[world-age-in-julia]] (`status: provisional`). Note added to [[separate-compilation]]; backlink added to [[lisp]].
- tags minted: none (reused `language-implementation`, `programming-languages`, `formal-methods`).
- images: none localized (PDF route); figure placeholders are code listings the summary describes.
- **hub deliberately not minted:** Julia. The paper is about one mechanism, not the language; worth revisiting if a source on Julia itself lands.

## [2026-10-31] ingest: DRM Sealing chapter (parked)

- run: **unattended** (`ingest-inbox`), entry 5 of 14. **Refused** after capture; no `wiki/` pages.
- source: `https://opendylan.org/books/drm/Sealing`, converter **jina**. The twin (`raw/2026-10-31-9-sealing-the-drm.md`, 107 words) is the book's navigation tree only; it stays in `raw/` as the evidence.
- retry suggestion: queue `https://opendylan.org/books/drm/Sealing_Overview` and `https://opendylan.org/books/drm/Declaring_Characteristics_of_Generic_Functions`, which carry the chapter's substance.

## [2026-10-31] ingest: Define Sealed Domain (Dylan Reference Manual)

- run: **unattended** (`ingest-inbox`), entry 6 of 14.
- source: `https://opendylan.org/books/drm/Define_Sealed_Domain`, converter **jina**. About 1,650 words; the twin opens with the DRM navigation tree, then the full section. No images.
- pages: [[define-sealed-domain]] (`status: provisional`); note on sealing added to [[separate-compilation]].
- tags minted: none (reused `language-implementation`, `programming-languages`, `type-systems`).
- **hub deliberately not minted:** Dylan. One reference-manual section is thin ground for a language hub; the parked Sealing chapter entry above would add more if retried.

## [2026-10-31] ingest: CLHS 3.2.2.3: Semantic Constraints

- run: **unattended** (`ingest-inbox`), entry 7 of 14.
- source: `https://lispworks.com/documentation/HyperSpec/Body/03_bbc.htm` (redirected to `www.lispworks.com`), converter **jina**. About 600 words; navigation GIFs skipped as undersized, no content images.
- pages: [[clhs-semantic-constraints]] (`status: provisional`); note added to [[separate-compilation]], backlink to [[lisp]].
- verified while authoring: the official LispWorks text *does* include the same-file call clause ("A call within a file to a named function that is defined in the same file refers to that function, unless that function has been declared notinline"). This had been flagged as unconfirmed when the source was chosen.
- tags minted: none.

## [2026-10-31] ingest: Chez Scheme User's Guide: System Operations

- run: **unattended** (`ingest-inbox`), entry 8 of 14.
- source: `https://cisco.github.io/ChezScheme/csug9.5/system.html`, converter **jina**. About 23,000 words for the whole chapter; the summary distills section 12.4 (compilation, evaluation, loading), which is what the source was queued for, and leaves the rest of the chapter (exceptions, timing, profiling) undistilled.
- pages: [[chez-scheme-system-operations]] (`status: provisional`); note added to [[separate-compilation]], backlink to [[chez-scheme]].
- tags minted: none.
- images: capture localized two (`img-39.png`, `img-40.png`), screenshots of Chez's HTML profiler output. **Dropped**: they illustrate profiling, not compilation. Nothing promoted; the raw bytes stay in `raw/assets/`.

## [2026-10-31] ingest: Flow-Directed Lightweight Closure Conversion

- run: **unattended** (`ingest-inbox`), entry 9 of 14.
- source: `https://engineering.purdue.edu/~qobi/papers/fdlcc.pdf` (Siskind, NEC Research Institute; the twin carries no venue line), converter **docling**. About 30,000 words; the benchmark tables extracted with some column misalignment, so the summary reports the paper's stated trends rather than individual table cells.
- pages: [[flow-directed-lightweight-closure-conversion]] (`status: provisional`); note added to [[separate-compilation]]; backlinks to [[closure-conversion]], [[escape-analysis]], [[scheme]].
- tags minted: none.
- **hubs deliberately not minted:** Stalin and Jeffrey Mark Siskind. One source; the paper names four companion papers (Siskind 2000a-d) covering Stalin's other analyses, any of which would justify them.
- **gap noticed:** those companion papers, and the Scheme->C, Gambit-C and Bigloo compilers it benchmarks against.

## [2026-10-31] ingest: raco exe: Creating Stand-Alone Executables

- run: **unattended** (`ingest-inbox`), entry 10 of 14.
- source: `https://docs.racket-lang.org/raco/exe.html`, converter **jina**. About 6,900 words (the chapter includes launcher reference material). No images.
- pages: [[raco-exe-creating-stand-alone-executables]] (`status: provisional`); note added to [[separate-compilation]], backlink to [[racket]].
- tags minted: none.
- **gap noticed:** `raco demod`, which the chapter recommends for smaller, faster executables; the Rhombus page queued for it returned a 403 in this run (next entry).

## [2026-10-31] ingest: Rhombus standalone guide (parked)

- run: **unattended** (`ingest-inbox`), entry 11 of 14. **Refused** after capture; no `wiki/` pages.
- source: `https://docs.racket-lang.org/rhombus/standalone.html`, converter **jina**. Jina reported `Target URL returned error 403: Forbidden`; the twin (`raw/2026-10-31-racket-page-not-found.md`) is a 30-word not-found page and stays in `raw/` as evidence.
- retry suggestion: the `raco demod` reference page in the main Racket docs covers the same pruning.

## [2026-10-31] ingest: Common Lisp Cookbook: Scripting, Command-Line Arguments, Executables

- run: **unattended** (`ingest-inbox`), entry 12 of 14. Queued as the fallback for the SBCL manual's `save-lisp-and-die` entry, whose URL was not confirmed.
- source: `https://lispcookbook.github.io/cl-cookbook/scripting.html`, converter **jina**. About 5,000 words. No images.
- pages: [[common-lisp-cookbook-scripting-and-executables]] (`status: provisional`); note added to [[separate-compilation]], backlink to [[lisp]].
- tags minted: none.
- left undistilled: the chapter's second half on command-line parsing with the Clingon library and on catching `C-c`, which bears on scripting but not on the separate-compilation question.
- caution: the size and startup table comes from a Reddit benchmark the Cookbook cites; the summary reports it as the Cookbook presents it.

## [2026-10-31] ingest: SBCL: A Sanely-Bootstrappable Common Lisp

- run: **unattended** (`ingest-inbox`), entry 13 of 14.
- source: `https://eprints-gro.gold.ac.uk/2336/1/sbcl.pdf` (Rhodes, Self-Sustaining Systems / S3 2008, accepted version), converter **docling**. About 5,300 words; five build-stage figures are placeholders, and the paper's prose describes each stage, which the summary follows.
- pages: [[sbcl-a-sanely-bootstrappable-common-lisp]] (`status: provisional`); note added to [[separate-compilation]], backlink to [[lisp]].
- tags minted: none.
- **hubs deliberately not minted:** SBCL, CMUCL, Christophe Rhodes. SBCL now appears in several summaries by name (Clasp, the Cookbook, this paper); an SBCL hub is a reasonable next step at curation.

## [2026-10-31] ingest: Another Module System for Scheme (parked)

- run: **unattended** (`ingest-inbox`), entry 14 of 14. **Refused** after capture; no `wiki/` pages.
- source: `https://mfleck.cs.illinois.edu/envision/scheme48/module/module.html` (Rees, "Another Module System for Scheme", 1993/1994), converter **jina**. The twin (`raw/2026-10-31-no-title.md`) holds only the abstract and the contents list of a LaTeX2HTML split document; it stays in `raw/` as evidence. Three navigation GIFs failed to download (404) and were left remote.
- the abstract is on point ("unique in the extent to which it supports both static linking and rapid turnaround during program development"), so the memo is worth retrying from its section pages.

## [2026-10-31] ingest: Implicit Phasing for R6RS Libraries

- run: **unattended** (`ingest-inbox`), local-file retry of the parked `implicit-phasing.pdf` entry.
- source: `inbox-files/1291151.1291197.pdf`, a local copy supplied by the curator after the URL's host failed to resolve. Converter **docling**; about 10,200 words, clean. The `inbox-files/` directory is gitignored, so the twin is the committed record.
- pages: [[implicit-phasing-for-r6rs-libraries]] (`status: provisional`); note on the opposing phase model added to [[separate-compilation]]; backlinks to [[abdulaziz-ghuloum]], [[r-kent-dybvig]], [[hygienic-macros]], [[scheme]].
- tags minted: none.
- the twin's capture title is the file name (`1291151-1291197`); the page uses the paper's real title.

## [2026-10-31] ingest: Extending the Scope of Syntactic Abstraction

- run: **unattended** (`ingest-inbox`), local-file retry of the parked `popl99.ps.gz` entry.
- source: `inbox-files/292540.292559.pdf`, a local copy supplied by the curator after the URL's host failed to resolve. Converter **docling**; about 8,300 words. The scanned original extracts with OCR noise in code examples (`)` read as `>`, `l` as `1`); the prose is legible and the summary reads through it.
- pages: [[extending-the-scope-of-syntactic-abstraction]] (`status: provisional`); note added to [[separate-compilation]]; backlinks to [[r-kent-dybvig]], [[chez-scheme]], [[hygienic-macros]].
- tags minted: none.
- **hub deliberately not minted:** Oscar Waddell. One source; revisit if his thesis or other work lands.

## [2026-11-01] ingest: Sealing (Dylan Reference Manual)

- run: **unattended** (`ingest-inbox`), local-file recovery of parked inbox line 64 (`https://opendylan.org/books/drm/Sealing`, whose chapter page holds only the table of contents).
- source: `inbox-files/drm-sealing-chapter.md`, assembled on 2026-11-01 at the curator's request by fetching the four content subpages (Sealing_Overview, Explicitly_Known_Objects, Declaring_Characteristics_of_Classes, Declaring_Characteristics_of_Generic_Functions) through Jina Reader and concatenating them in chapter order, each under a heading with its URL. The chapter and subpage URLs are recorded in the twin's header, since `source:` is the local path. Converter **markitdown**; about 960 words. Define_Sealed_Domain was not re-included; it was ingested separately as [[define-sealed-domain]].
- pages: [[sealing-dylan-reference-manual]] (`status: provisional`); hub [[dylan]] created (`status: provisional`), now that two Dylan sources exist; note in [[separate-compilation]] extended with sealing-by-default.
- tags minted: none.
- inbox line 64 left parked as the record of the failed chapter-page capture.

## [2026-11-01] ingest: Another Module System for Scheme

- run: **unattended** (`ingest-inbox`), local-file recovery of parked inbox line 73 (`https://mfleck.cs.illinois.edu/envision/scheme48/module/module.html`, a LaTeX2HTML front page holding only the table of contents).
- source: `inbox-files/rees-another-module-system-for-scheme.md`, assembled on 2026-11-01 at the curator's request. Jina Reader timed out on the host (HTTP 422, navigation timeout), so node1.html through node10.html were fetched directly, converted with MarkItDown, stripped of LaTeX2HTML navigation bars and page footers, and concatenated in order with each page's URL. The references page (node11) was omitted. The memo and page URLs are recorded in the twin's header, since `source:` is the local path. Converter **markitdown**; about 3,900 words.
- figures: LaTeX2HTML rendered the configuration-language grammar (Figure 1), the `structure-ref` and `define-module` syntax, and some symbols as GIFs. They were not fetched and appear in the twin as broken relative image links; the prose around them is intact. A complete single-file LaTeX source exists at `https://gitea.scheme.org/scsh-conservatory/scsh-0.5/raw/commit/2302efe24e2909da58fc344810db96e89c3bc42a/doc/module.tex`.
- pages: [[another-module-system-for-scheme]] (`status: provisional`); hub [[jonathan-rees]] created (`status: provisional`); notes added to [[separate-compilation]] on macro auxiliary bindings, the ban on assigning imported variables, and the static linker; backlinks to [[scheme-48]], [[richard-kelsey]], [[hygienic-macros]].
- tags minted: none.
- inbox line 73 left parked as the record of the failed front-page capture.

## [2026-11-01] ingest: Standalone Rhombus Programs

- run: **unattended** (`ingest-inbox`), retry of parked inbox line 70 (`https://docs.racket-lang.org/rhombus/standalone.html`, HTTP 403) at the section's current location in the Rhombus Guide.
- source: https://docs.racket-lang.org/rhombus-guide/standalone.html. Converter **jina**; about 230 words, which is the whole section.
- figures: one image localized (the Racket logo from the page header); dropped, not distilled, not promoted.
- pages: [[standalone-rhombus-programs]] (`status: provisional`); note added to [[separate-compilation]] on `raco dist` and `raco demod`; backlink to [[racket]].
- tags minted: none.
- **hub deliberately not minted:** Rhombus. One short source; revisit if more Rhombus material lands.
- inbox line 70 left parked as the record of the failed capture at the old path.

## [2026-11-01] query: Separate Compilation and Standalone Executables in Dynamic Lisps

- question: why separate compilation and small standalone executables are hard in dynamic Lisp-family languages, and the approaches taken; groundwork for a later write-up on how the curator's Emit Scheme addresses them with LLVM.
- filed as [[separate-compilation-and-standalone-executables-in-dynamic-lisps]] (`status: reviewed`); backlink added to [[separate-compilation]].
- cited: [[composable-and-compilable-macros]], [[implicit-phasing-for-r6rs-libraries]], [[extending-the-scope-of-syntactic-abstraction]], [[another-module-system-for-scheme]], [[clhs-semantic-constraints]], [[world-age-in-julia]], [[dylan]], [[sealing-dylan-reference-manual]], [[define-sealed-domain]], [[chez-scheme-system-operations]], [[porting-racket-to-chez-scheme]], [[flow-directed-lightweight-closure-conversion]], [[raco-exe-creating-stand-alone-executables]], [[standalone-rhombus-programs]], [[common-lisp-cookbook-scripting-and-executables]], [[sbcl-a-sanely-bootstrappable-common-lisp]], [[why-janet]], [[clasp]], [[lessons-learned-implementing-common-lisp-with-llvm]], [[separate-compilation]].
- coverage gaps noted at query time: no ingested source treats LLVM-specific module linkage or symbol naming for a Lisp, no dedicated tree-shaker paper, and ECL's compile-to-C design appears only via the Cookbook. The answer's LLVM linkage/LTO remarks are marked as not corpus-backed.
- tags minted: none.

## [2026-11-15] ingest: Formalizing the US tax code

- Run: unattended (`ingest-inbox`). Source: https://lexifina.com/blog/formalizing-the-us-tax-code. Converter: jina. Immutable twin: `raw/2026-11-15-formalizing-the-us-tax-code.md`.
- Created [[formalizing-the-us-tax-code]], entity [[lexifina]], and concepts [[legislation-formalization]] and [[lean-proof-assistant]]. Added notes and source backlinks to [[formal-methods]] and [[agentic-coding]], and cataloged the new pages in the index.
- Curator note: interest in applicability beyond tax law. The significance section distinguishes plausible transfer of structural checks and model validation from demonstrated generality; the article's tax findings remain attributed reports, with translation, coverage, and expert-review limits explicit.
- Tags minted: `legislation-formalization`. Other tags reused: `formal-methods`, `program-verification`, `agentic-coding`.
- Figures: inspected the localized SVG dependency map by rendering a temporary PNG outside the repository. Distilled its three groups, scale, and dependency depth into summary prose. Promoted none; the immutable SVG remains linked from its raw twin.
- Gaps noticed: the source's earlier auto-formalisation-of-law discussion and global-law code repository are linked references, not independently ingested sources in this operation. Applicability to other legislative domains was not established by the tax article.
- Inbox entry checked off; original curator note retained.

## [2026-11-15] ingest: Efficient and Safe-for-Space Closure Conversion

- Run: unattended (`ingest-inbox`), resolving parked inbox line 101 from a curator drop. Source: https://dl.acm.org/doi/epdf/10.1145/345099.345125 (Shao & Appel, TOPLAS 22(1), 2000).
- Acquisition: the automatic chain failed earlier today (bot check on the `epdf` and rewritten `pdf` URLs, no usable OpenAlex PDF, no arXiv match, direct fetch 403, no Wayback snapshot). The curator downloaded the PDF in a browser and dropped it at `inbox-files/efficient-and-safe-for-space-closure-conversion.pdf`. Captured with `--source-url`; twin `raw/2026-11-15-efficient-and-safe-for-space-closure-conversion.md` records `acquired-via: manual` and `local-copy:`. Converter: docling.
- Pages: created [[efficient-and-safe-for-space-closure-conversion]] and entity [[zhong-shao]]. Notes added to [[closure-conversion]], [[safe-for-space]], [[andrew-appel]], [[standard-ml]], and [[lambda-lifting]]; source backlink added to [[continuation-passing-style]]. Index updated.
- Curator note: Shao & Appel's nested, shared closures as the alternative to flat closures that Keep's O(0) paper weighs, and as the algorithm behind the safe-for-space rule. The significance section is built on both points.
- Tags minted: none. Reused `programming-languages`, `language-implementation`, `continuations`, `standard-ml`.
- Figures: none localized (PDF route). Figure 1's three closure representations and the algorithm's tables are distilled into prose.
- Gaps noticed: the LFP 1994 preliminary version ("Space-Efficient Closure Representations"), Appel & Shao's 1996 companion paper on stack versus heap locality, Shao's dissertation, and Clinger's 1998 formal definition of proper tail recursion and SSC are cited but were not ingested sources at the time of this run. No hub was minted for FLINT.

## [2026-11-15] lint: correct summary sources that recorded local stand-ins

- Run: curator-requested repair. Four summaries filed from hand-fetched copies before `--source-url` existed recorded a gitignored `inbox-files/` path as `source:`. Each is corrected to the URL the curator originally queued, under the newly documented *Correcting a summary's `source:`* exception in `CLAUDE.md`. Front-matter `source:` line only; no body text changed.
- [[implicit-phasing-for-r6rs-libraries]]: `inbox-files/1291151.1291197.pdf` → https://legacy.cs.indiana.edu/~dyb/pubs/implicit-phasing.pdf
- [[extending-the-scope-of-syntactic-abstraction]]: `inbox-files/292540.292559.pdf` → https://legacy.cs.indiana.edu/~dyb/pubs/popl99.ps.gz (the ingested copy was the ACM PDF of the same POPL '99 paper).
- [[sealing-dylan-reference-manual]]: `inbox-files/drm-sealing-chapter.md` → https://opendylan.org/books/drm/Sealing (content was assembled from the chapter's subpages).
- [[another-module-system-for-scheme]]: `inbox-files/rees-another-module-system-for-scheme.md` → https://mfleck.cs.illinois.edu/envision/scheme48/module/module.html (content was assembled from node1 through node10).
- Raw twins are immutable and keep their `inbox-files/` sources, so for these four the twin and summary `source:` differ; `raw:` links them.
- Left alone: [[the-development-of-chez-scheme]], [[a-nanopass-framework-for-commercial-compiler-development]], and [[implementation-strategies-for-first-class-continuations]] record working `doi.org` URLs rather than the queued `epdf` and Springer strings.


## [2026-11-23] ingest: The Usefulness of Useless Knowledge

- Run: unattended (`ingest-inbox`). Source: https://www.ias.edu/sites/default/files/library/UsefulnessHarpers.pdf. Converter: docling; acquisition: primary. Twin: `raw/2026-11-23-usefulnessharpers.md`.
- Created [[the-usefulness-of-useless-knowledge]], entity [[abraham-flexner]], and concept [[curiosity-driven-research]]. Index updated. The summary connects the argument to [[the-llvm-compiler-infrastructure]].
- Curator note preserved in significance: pursuing knowledge and following passions can enable progress without directly targeting it.
- Tags minted: `curiosity-driven-research`. Reused: `education`.
- Figures: none localized (PDF route); no figures promoted or distilled. Extraction contains minor OCR and column-order artifacts but the essay is complete and legible.
- Inbox entry checked off in place.
