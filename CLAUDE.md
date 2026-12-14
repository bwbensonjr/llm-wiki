# llm-wiki — conventions

An LLM-managed knowledge wiki: a local-first git repo of Markdown files. The
human curates sources and asks questions; the LLM summarizes, cross-references,
files, and keeps the books — and on the unattended path also exercises the
judgment calls (classification, tags, figure selection, drafted significance)
that the curator would otherwise make live. Pages it writes are final as
committed; the curator's voice on that path is the note left on the `inbox.md`
line, and any later correction is an ordinary edit. These conventions are
binding for any operation that reads or writes wiki content.

## Two-layer storage

| Layer   | Mutability | Authored by | Contains                                   |
|---------|------------|-------------|--------------------------------------------|
| `raw/`  | immutable  | converter   | mechanical Markdown twin of each source    |
| `wiki/` | evolving   | LLM + human | summaries, hub pages, `index.md`, `log.md` |

A `raw/` twin, once written, is **never** edited or renamed by a later
operation. All judgment lives in `wiki/`.

## Page taxonomy

Every knowledge page carries a `type` front-matter field, one of:

- `summary` — **source-anchored.** Exactly one per ingested source, written
  once at ingest (two narrow later edits are authorized: see *Corpus independence*
  and *Correcting a summary's `source:`*).
  The "leaves." Stored in `wiki/summaries/`.
- `entity` — a person, organization, or place. A "hub." `wiki/entities/`.
- `concept` — an abstract idea or topic. A "hub." `wiki/concepts/`.
- `analysis` — a filed-back query answer or comparison. `wiki/analyses/`.
  Produced by the `query` command.

A `type` outside this set is invalid: halt and report rather than write.

Two bookkeeping files live at `wiki/` root:

- `wiki/index.md` — catalog of every page, grouped by type, each a `[[wikilink]]`
  plus a one-line summary. Updated on every ingest.
- `wiki/log.md` — append-only timeline. One `## [<date>] <op>: <subject>` entry
  per operation; never rewrite existing entries. The `<op>` vocabulary is
  `ingest` (a filed source — an unattended one says so in its body), `query` (a
  filed-back analysis), and `lint` (a repair run). Older entries also use
  `curate`, from a review command that has since been removed; they stay as
  written.

**Wikilinks in `log.md`.** Because the log is append-only and the corpus is not, a
`[[wikilink]]` in a log entry can be un-made by a later operation that the log is
forbidden to go back and repair. Two rules follow:

- **Name a page in plain text when the entry is recording its removal** — a page
  deleted, or a variant folded away by a merge. Its slug in backticks, plus the
  source URL for a deleted summary. A link written to a page you are
  deleting in the same breath is born broken, and it is the one case the writer can
  always see coming. Elsewhere in the log, link normally: most pages persist, and
  clickable history is worth having.
- **An unresolvable wikilink in `log.md` is not a `lint` defect.** The log records
  what was true when the entry was written. `lint` must skip `log.md` in its
  broken-link check rather than report a defect that no operation is permitted to
  fix.

Folders mirror `type`. They exist for legibility and to give an unambiguous
"write here" rule — Obsidian resolves links by filename regardless of folder.

## Front-matter

Raw twin — `raw/<date>-<slug>.md`:

```yaml
---
source: <original URL or local path>
fetched-at: <YYYY-MM-DD>
converter: jina | docling | markitdown | ghostscript+docling | youtube
acquired-via: primary | url-rewrite | openalex | unpaywall | arxiv | direct | wayback | manual
fetched-from: <URL actually fetched>      # only when it differs from source:
local-copy: <inbox-files/... path>        # only for a hand-fetched copy
---
```

`source:` is always the original URL the curator queued, whatever produced the
content; `acquired-via:` and `fetched-from:` say where it really came from (see
*Fallback acquisition*). Twins written before these fields existed lack them and
stay as written.

Summary page — `wiki/summaries/<slug>.md`:

```yaml
---
type: summary
title: <Human-readable title>
created: <YYYY-MM-DD>
source: <original URL or local path>
raw: raw/<date>-<slug>.md
tags: [<tag-a>, <tag-b>]
---
```

A summary points both ways: `source:` to the live URL/path, `raw:` to the local
twin. Its body has exactly two named sections: `## Summary` (LLM's neutral
distillation) and `## Why this matters` (the resource's significance to the
curator).

**Correcting a summary's `source:`.** `source:` is the source's identity: the URL the
curator queued, which the unattended duplicate check compares against. A summary
filed before `--source-url` existed may instead record a local stand-in, such as a
hand-fetched copy under `inbox-files/`. That directory is gitignored, so the path
means nothing on another machine or on the published site, and a re-queue of the real
URL would slip past the duplicate check. Such a `source:` **may be corrected** to the
original URL. This is the second authorized exception to write-once, and it is
narrower than the first: it changes that one front-matter line and nothing else, never
the body. The raw twin keeps its own `source:` (it is immutable), so the two may
disagree; `raw:` still ties them together, and the correction is recorded in
`wiki/log.md` naming the old and new values. A `source:` that is already a working URL
for the same work (a `doi.org` link where an `epdf` link was queued, say) is not a
defect and is left alone.

On the interactive path the curator supplies `## Why this matters` in their own
words. On the unattended path the LLM drafts it, seeded by the `inbox.md` curator
note when one was given. Either way the body carries no inline authorship
disclaimer.

Hub page — `wiki/entities/<slug>.md`, `wiki/concepts/<slug>.md`:

```yaml
---
type: entity | concept
title: <...>
created: <YYYY-MM-DD>
tags: [<...>]
---
```

Unlike a summary or an analysis, a hub has **no fixed body shape.** It opens with a
lead paragraph defining the thing and ends with `## Sources`; `## Notes` in between
is **optional** and is not a `lint` defect either way. The section exists to hold
understanding *aggregated across sources*, so it earns its place once a hub has more
than one — a single-source hub whose lead already says the thing has nothing to put
there, and an empty `## Notes` heading is worse than none. Put the substance
wherever it reads best; a longer lead is a fine answer.

Analysis page — `wiki/analyses/<slug>.md`:

```yaml
---
type: analysis
title: <Human-readable title>
created: <YYYY-MM-DD>
question: <the original question, verbatim>
tags: [<tag-a>, <tag-b>]
sources: ["[[<cited-page>]]", "[[<cited-page>]]"]
---
```

The `sources:` value is a YAML list of quoted `[[wikilink]]` strings. The quotes
are required: bare `[[...]]` is invalid YAML and breaks strict parsers (e.g. the
publish pipeline), even though Obsidian tolerates it. Obsidian still renders the
quoted wikilinks as links in the property.

An analysis is a filed-back `query` answer. `question:` records the prompt that
produced it and `sources:` lists the wiki pages it cites. Like a summary, its
body has exactly two named sections: `## Answer` (the LLM's corpus-grounded
synthesis, with inline `[[wikilinks]]`) and `## Why this matters` (the curator's
commentary). Every cited claim
must trace to a real page; outside knowledge, if included, is marked as not
corpus-backed.

Page templates live in `templates/` (`summary.md`, `entity.md`, `concept.md`,
`analysis.md`).

## Corpus independence

A knowledge page describes **its subject**. It never asserts what the wiki does or
does not contain. A page's prose is written once; the corpus grows continuously and
unattended, so any sentence whose truth depends on corpus membership is a latent
defect with a delayed trigger — and nothing detects it, because a stale claim is
grammatically fine, its front-matter is valid, and its wikilinks still resolve.

The test, applied to every sentence at the moment of writing, is **falsifiability by
ingest**:

> Would ingesting some plausible future source make this sentence false?

If yes, do not write it. Two classes of claim fail this test:

- **Presence or absence** — that a work is or is not an ingested source, that no page
  covers some topic, that this is the corpus's first page on a subject. *"His Scheme
  311 compiler is not itself an ingested source"* was true when written and false the
  next morning.
- **Corpus-scoped superlatives and counts** — *"the corpus's only measurement of that
  trade-off"*, *"the wiki's clearest source on closure conversion"*, *"several pages
  here mentioned him before he had a page of his own"*. Less obvious grammar, identical
  bug: the next ingest overturns it.

**The repair is to say what is true of the subject and stop.** Name the work, drop the
clause about the corpus. An absence claim adds nothing a reader wants — they can see
which pages exist. So *"his Scheme 311 compiler, an early Scheme-to-C compiler, is not
itself an ingested source"* becomes *"his Scheme 311 compiler, an early
Scheme-to-C compiler"*.

Two things are **explicitly permitted**, and over-applying the rule to them is itself a
violation — a wiki that never orients a page among its neighbors has worse hubs than one
that does:

- **Sibling orientation.** *"Sits in this wiki's collection of Scheme implementations
  alongside Chez Scheme and Racket"* is fine. A future ingest *adds* to that
  collection without falsifying the sentence. The rule is not "avoid mentioning the
  wiki"; it is "do not assert something a later ingest can overturn." Ranking or
  claiming completeness over such a grouping is what crosses the line.
- **Superlatives scoped to a source.** *"The only strategy in the paper that is
  zero-overhead"* and *"the paper's only measurement of compile-time cost"* are claims
  about the source, not the corpus, and no ingest can touch them. Remediation must read
  each site rather than rewriting by pattern, because these look superficially alike.

**`wiki/log.md` is exempt.** Its entries are dated, append-only records of what was true
at a moment, so *"no ingested source covered it"* is **correct** there and is never
rewritten — the same reasoning that makes an unresolvable wikilink in the log not a
`lint` defect (see *Wikilinks in `log.md`* above). This is where a noticed gap belongs:
when an operation observes that the corpus does not yet cover something — a work it
cannot link, a hub it declines to mint — that observation goes in the run's log entry
and never into a knowledge page.

This constraint is **not** a `lint` concern. Telling a banned claim from permitted
orientation requires reading prose for meaning, which is judgment, not structure; a
phrase matcher would fire on exactly the sibling-orientation sentences the rule protects.
It binds instead at authoring time on both paths. A violation found later — these
claims go false after they are written — is corrected by an ordinary curator edit.

Correcting one of these claims is one of **two authorized exceptions** to a `summary`
being written once at ingest (the other is *Correcting a summary's `source:`*, below the
summary front-matter), and it is narrow: it extends to removing or rephrasing the
offending clause and never to revising the distillation. Without the exception, the
write-once rule would preserve a known-false sentence indefinitely.

## The inbox queue (`inbox.md`)

`inbox.md` at the **repo root** is the queue of sources awaiting unattended
ingest. Each entry is one Markdown checklist line — a URL or local path, plus an
optional separator and free-text curator note. The checkbox carries the state:
`- [ ]` unprocessed, `- [x]` ingested, `- [!]` parked and **needing the curator**,
`- [-]` dead or rejected (out of scope, not a single document, or demoted by the
curator; never retried, needs nothing). The unattended path updates checkboxes in
place and **never deletes an entry**, which is what makes re-runs idempotent and
keeps the file a legible record of what was queued.

**The manual-fetch loop.** A `- [!]` annotation records the date, the reason, the
attempts already made, and a drop path:
`— 2026-11-15: bot check; tried url-rewrite, openalex (no OA PDF), wayback (none)
→ drop: inbox-files/<title-slug>.pdf`. The curator fetches the source by any
legitimate means (a browser, library access) and saves it at that path; any
extension with the same stem counts, so an assembled `.md` can satisfy a `.pdf`
drop. The next `ingest-inbox` run captures it with `--source-url` and flips **the
same line** to `- [x]`; no second line is written. `wiki-capture --pending --text`
lists what is waiting (offline), and with `LIBRARY_PROXY_PREFIX` set (e.g.
`https://proxy.example.edu/login?url=`, in `mise.local.toml`) it adds a proxied
link for each. Parked lines written before drop paths existed show as "no drop
path"; adding a `→ drop:` token by hand opts one into the loop.

The curator note is the only genuine curator voice available at unattended ingest
time; when present it seeds that page's drafted `## Why this matters`.

It lives at the root, **not** under `wiki/`, on purpose: it is not a knowledge
page, so Quartz must not publish it and `lint` must not read it as a page missing
a `type`. It is committed rather than gitignored so the curator can append to it
from another machine.

**There is no per-run batch cap** — deliberately. The queue's length is the
curator's throttle. Revisit only if unbounded runs prove
to be a problem in practice.

## Wikilinks & Obsidian

All cross-references use Obsidian-compatible `[[wikilinks]]` that resolve by
page **filename** (the slug), independent of folder. The whole wiki is one git
repo; pages are plain Markdown with YAML front-matter so they open directly in
Obsidian.

## Slugs

Slug = the title slugified: lowercased, ASCII, spaces and punctuation collapsed
to single hyphens. Collisions get a numeric suffix (`-2`, `-3`, …).

- Raw twin (Phase 1): slug from the **source's extracted title** (converter H1 /
  document title), falling back to the URL path segment or local filename. Keeps
  a `<date>-` prefix for chronology and collision resistance.
- Wiki summary (Phase 2): slug from the **final human-readable `title`** — settled
  during the interview on the interactive path, chosen by the LLM on the
  unattended one — with no date prefix. This is the canonical slug for links.

## Tags

Prefer tags already in use in the wiki over minting near-duplicates. A genuinely
new tag is never minted silently — but *when* it is approved depends on the path:

- **Interactive** (`file`, `query`): surface every new tag explicitly for the
  user to approve or redirect **before commit**.
- **Unattended** (`ingest-inbox`): there is no approver present. The tag may be
  committed, and that ingest's `wiki/log.md` entry names every tag the run
  minted, so the new vocabulary stays visible.

Corpus-wide tag cleanup (near-duplicate and orphan tags across the whole corpus)
is the `lint` command's job, not ingest's.

## Converter routing (Phase 1)

`file <uri-or-path>` and `ingest-inbox` both use `wiki-capture` to write the raw
twin. It delegates acquisition and conversion to `source-ingest`, which uses
the fetched content type ahead of the URL extension. [Backend setup and settings](https://github.com/bwbensonjr/source-ingest#backends-and-configuration)

- **YouTube video URL** (`youtube.com`, `www.`/`m.`/`music.` subdomains, `youtu.be`)
  → **YouTube transcript route**, recognized by host *before* any content-type probe
- web URL (HTML) → Jina Reader (`https://r.jina.ai/<url>`). `r.jina.ai` now
  requires auth; set `JINA_API_KEY` in the environment (sent as a Bearer token).
- PDF (local or URL resolving to PDF) → Docling
- **PostScript** (`.ps`, `.eps`, or served as `application/postscript`) →
  **ghostscript, then Docling**
- any other file type → MarkItDown

Conversion is all-or-nothing: on any failure, write nothing and report why.

### Fallback acquisition

The route above is the **primary** attempt. When it fails, or its output is a
**stub**, `wiki-capture` tries further candidates in a fixed order, and each goes
back through the same router:

1. `url-rewrite` — known publisher forms (ACM `doi/epdf/`, `doi/abs/` →
   `doi/pdf/`; arXiv `abs/` → `pdf/`).
2. `openalex` — open-access PDF locations for the DOI extracted from the URL
   (`doi.org`, ACM, Springer, any `10.NNNN/` path). Keyless.
3. `unpaywall` — the same lookup, **only** when `UNPAYWALL_EMAIL` is set (Unpaywall
   requires a contact email; it is never defaulted and never written to a twin or
   to `inbox.md`).
4. `arxiv` — a title search, accepted only on an exact normalized title match.
5. `direct` — after a failed or stubbed Jina primary: fetch the HTML ourselves and
   convert it locally with MarkItDown (no image localization on this step).
6. `wayback` — the Wayback Machine's closest `id_` snapshot of the URL.

Steps self-select and run lazily, so a primary success costs nothing extra. Local
files and YouTube videos have only the primary attempt.

**Stubs are rejected before the twin write**, mechanically: Jina's own
`Warning: Target URL returned error NNN` / CAPTCHA warnings, bot-check phrases
("Just a moment...", "Performing security verification"), error-page titles,
JavaScript reader shells (ACM ePDF), and, for PDF and PostScript from a URL, fewer
than 150 words. A stub is a failed attempt, so no junk twin reaches `raw/`. The
unattended path's plausibility judgment remains the second check for subtler cases
(a bibliography-only extraction, a table-of-contents landing page).

When every candidate fails, the error JSON carries `attempts` (step, URL, outcome)
and `title` (the best title learned, e.g. from OpenAlex), which the unattended path
uses for the park annotation and drop path.

**Limits.** Acquisition never tries to defeat a bot check or captcha, never uses
shadow libraries, and sends no curator data anywhere except the opt-in Unpaywall
email. A source that only those would unlock goes to the curator as a manual
fetch (see *The inbox queue*).

**Hand-fetched copies keep their URL.** `wiki-capture <file> --source-url <url>`
converts a local file but records `source: <url>`, `local-copy: <file>`, and
`acquired-via: manual`, so the summary's `source:` and the duplicate check use the
real URL rather than an `inbox-files/` path.

**The PostScript route is two-stage**, because PostScript is a page-description
language with no extractable structure: `gs` renders it to a temporary PDF and the
ordinary Docling route converts that, so PostScript inherits the same layout handling
as every other PDF. The twin records `converter: ghostscript+docling` — naming both
stages, since a twin is the audit record of how its own content was produced and
`raw/` cannot be corrected later.

Two details worth knowing:

- **Gzipped PostScript is recognized.** `.ps.gz` is how tech-report servers publish,
  and it defeats both ordinary detection mechanisms — `os.path.splitext` sees only
  `.gz`, and the served content type (`application/x-gzip`) describes the envelope
  rather than the payload. So the path is matched past its compression suffix, a gzip
  content type is treated as uninformative, and decompression keys off the gzip magic
  bytes rather than the name.
- **ghostscript is an external system binary**, not a Python dependency, so it can be
  missing where the rest of the pipeline works. Its absence fails with a message that
  names it (`ghostscript (gs) not found on PATH`) rather than looking like unparseable
  content — see the toolchain section.

Old `dvips`-produced PostScript often extracts with **ligature artifacts**: `fl`
renders as `/`, so "flow analysis" arrives as `/ow analysis`. That is a font-encoding
artifact of the source, not a broken capture, and since `raw/` is immutable it stays in
the twin. The text remains legible and `wiki/` is a distillation rather than a
transcript, so this is tolerated, not repaired.

**The YouTube route reads the transcript, not the page.** A watch page is served as
`text/html`, so the content-type router would hand it to Jina and file the video's
description instead of what is said in it. YouTube hosts are therefore matched by
host first, with no probe. The twin's body is the video title (H1), a metadata list
(channel, published date, duration, and transcript language and kind: *authored* or
*auto-generated*), `## Description`, and `## Transcript` in timestamped paragraphs of
about 60 seconds, under one `###` heading per chapter when the video has chapters.
Metadata comes from `yt-dlp` and captions from `youtube-transcript-api`. Neither
needs a key or downloads any media. Details:

- **Transcript choice** is authored English, then auto-generated English, then
  authored and then auto-generated in the video's original language. Never translated.
- **No transcript, no twin.** Captions disabled, video private/removed/members-only/
  age-gated, a stream still live, or YouTube refusing the request each fail capture
  with a reason naming the cause. A metadata-only twin is never written. A YouTube URL
  that names no single video (playlist, channel) is refused, not handed to Jina.
- **One video, one `source:`.** The twin records
  `https://www.youtube.com/watch?v=<id>` whatever share link was filed (`si=`, `t=`,
  `list=` dropped), and the CLI's JSON returns it as `source`. The summary's
  `source:` must use that value. `wiki-capture --canonical <url>` prints the same form
  with no network access, which is what the unattended duplicate check compares.
- **Auto-generated captions mis-hear proper nouns.** Like ligature artifacts, that
  stays in the immutable twin and is tolerated. The twin's metadata says which kind
  of transcript it is, so authoring can treat names in an auto-generated one with
  suspicion.
- **YouTube blocks datacenter IPs.** A cloud run may park every YouTube entry with
  "YouTube refused the request" while the same run on a laptop works. Both libraries
  scrape unofficial endpoints and break without notice. The usual fix is
  `uv lock --upgrade-package yt-dlp --upgrade-package youtube-transcript-api`.

## Image handling

Image localization is **default-on and scoped to the web/Jina route.** For a web
page, Phase 1 automatically:

- downloads that source's **content** images into `raw/assets/<twin-stem>/` —
  immutable raw bytes, the source of truth, keyed to the twin's filename stem;
- rewrites the twin's image links to those local relative paths (done before the
  single twin write, so the immutable twin is never edited after the fact);
- skips avatars/thumbnails/undersized images mechanically (no LLM judgment), and
  tolerates a single image's download failure by leaving its link remote.

The mechanical filter is the selectivity control, so a text-dominant page yields
no content images and downloads nothing. Pass `--no-images` to `wiki-capture` to
suppress localization entirely for the rare page whose figures are worthless.

A figure's *knowledge* reaches `wiki/` as **prose**. On the **interactive** path
the Phase 2 interview is the review/consent point — the LLM presents the localized
figures, distills the meaningful ones into `## Summary`, and the user drops any
noise. On the **unattended** path there is no interview, so that judgment is the
LLM's: it decides which figures carry meaning, distills those, and drops the rest.
A dropped figure is not distilled or promoted; its `raw/assets/` bytes remain. Those
surviving bytes are **not** a defect — dropping is the common case, so a raw asset
that never reached `wiki/` is the design working, not drift. What `lint` checks is
that the twin↔assets correspondence holds: no `raw/assets/<stem>/` without its
`raw/<stem>.md`, no asset file its own twin does not link to, no twin link pointing
at an asset that is not there. Because `raw/` is immutable, those findings are
**reported and never repaired**. A figure's *bytes* reach the
published site only by **lazy promotion** — when a figure must be seen (prose
cannot carry it) and either the user approves or, unattended, the LLM so judges, a
curated copy moves into `wiki/assets/` (created on first use) and is embedded in
the summary as `![[<filename>]]`; the `raw/assets/` original stays the source of
truth. That leading `!` makes it a distinct link class: an **embed resolves against
`wiki/assets/`**, not against page slugs, so it is checked against the files there
and never against the page set. Unattended
figure decisions — which figures were distilled, which were promoted — are recorded
in that ingest's `wiki/log.md` entry. Removing a promoted figure from a page later
deletes its copy from `wiki/assets/`, leaving the `raw/assets/` original in place.
Both `raw/assets/` and `wiki/assets/` are content and are committed — they are not
in `.gitignore`.

## Python

This repo's `uv` project exposes `wiki-capture` and pins the standalone
`source-ingest` dependency in `uv.lock`. Install with `uv sync --locked --python 3.13`.
Use `uv` for Python package management and double quotes for strings.

## Toolchain (mise)

Tooling is managed by [mise](https://mise.jdx.dev). `mise.toml` (committed) pins
what the project needs — `python`, `uv`, `node`, and the **openspec** CLI
(`npm:@fission-ai/openspec`). mise auto-activates per directory, so once it's
installed, `cd`-ing into the repo puts the right tools on `PATH`. Run mise-only
tools explicitly when needed, e.g. `mise exec -- openspec validate <change>`.

**One tool sits outside the pinned toolchain: ghostscript**, used by the PostScript
capture route. mise has no registry entry or aqua backend for it, so it cannot be
pinned in `mise.toml`; install it from the system package manager
(`brew install ghostscript`). This is the only non-Python, non-mise dependency, and it
is needed *only* for PostScript sources — every other route works without it, and a
PostScript capture attempted without it fails naming the missing binary rather than
looking like a conversion error.

**Secrets never go in `mise.toml`.** `JINA_API_KEY` (used by the Jina Reader
route) belongs in `mise.local.toml`, which is gitignored:

```toml
# mise.local.toml  (do NOT commit)
[env]
JINA_API_KEY = "jina_..."
# Optional: enables the Unpaywall fallback lookup (sent to Unpaywall only).
UNPAYWALL_EMAIL = "you@example.org"
# Optional: proxied links in `wiki-capture --pending`.
LIBRARY_PROXY_PREFIX = "https://proxy.example.edu/login?url="
```

mise merges `mise.local.toml` over `mise.toml`, so the key is on your
environment without ever entering git history.

## Version control & `.gitignore`

Commit content and code; never commit generated, machine-local, or
session-local state. The current `.gitignore` covers:

- **Editor/OS cruft** — `*~`, `.DS_Store`.
- **Python build artifacts** — `__pycache__/`, `*.py[cod]`, and the `.venv/`
  virtualenv. These are regenerated by `uv`; the lockfile `uv.lock` *is*
  tracked (it pins dependencies), but the resolved environment is not.
- **Obsidian local config** — the whole `.obsidian/` vault folder. It is
  auto-created when the vault is opened and is dominated by `workspace.json`,
  which stores per-machine UI state (pane layout, panel widths, last-open
  files) that churns every session and conflicts on merge. It is not content
  and Obsidian regenerates it from defaults, so it stays on disk but untracked.
- **Local mise overrides** — `mise.local.toml`, which holds machine-local
  config and secrets (e.g. `JINA_API_KEY`). The committed `mise.toml` stays
  secret-free.
- **Publish pipeline artifacts** — `public/` (built site), `.quartz/` (the
  pinned Quartz checkout cloned at build time), and `node_modules/`. All are
  regenerated by `scripts/build-site.sh` and never committed.

Rule of thumb: if a file is rebuilt automatically or differs per machine, it
belongs in `.gitignore`, not the repo. When staging, prefer explicit paths over
`git add -A` so regenerated state is not swept in by accident.

## Publishing

The curated `wiki/` layer is published as a static HTML site with
[Quartz](https://quartz.jzhao.xyz) and hosted on GitHub Pages. Publishing is
read-only over `wiki/`; it never reads or alters `raw/`.

- **Renderer** — Quartz v4, pinned in `scripts/build-site.sh`. Quartz is a
  project scaffold, not an npm library, so the script clones the pinned version
  into `.quartz/` (gitignored), overlays the repo-root `quartz.config.ts`,
  `quartz.layout.ts`, and tracked components under `quartz/components/`, and
  builds with `npm run quartz -- build --directory wiki --output public`. Content is
  read in place; pointing `--directory` at `wiki/` is what structurally excludes
  the `raw/` twins.
- **Config** — `quartz.config.ts` and `quartz.layout.ts` live at the repo root;
  custom summary-link components live under `quartz/components/`. These are the
  tracked Quartz customization surfaces. Their `./quartz/...` imports resolve
  only after the files are copied into `.quartz/`, so an unresolved-import warning in the repo is
  expected. Keep customization minimal (title, `baseUrl`); wikilink resolution
  relies on `CrawlLinks({ markdownLinkResolution: "shortest" })`.
- **Summary links** — `Source` opens the HTTP(S) URL in `source:`; `Markdown`
  opens the captured twin in GitHub's `bwbensonjr/llm-wiki/blob/main/` file view,
  using `raw:`. Ineligible destinations are omitted independently. Raw twins
  remain outside the Quartz content root and are not copied into the site.
- **Deploy** — `.github/workflows/publish.yml` builds and deploys to GitHub
  Pages on push to `main` and on `workflow_dispatch`. Enabling Pages (Settings →
  Pages → Source = GitHub Actions) is a one-time manual maintainer step.
- **Front-matter must be valid YAML** — Quartz uses a strict YAML parser. Bare
  `[[wikilinks]]` in front-matter values (e.g. the analysis `sources:` field)
  break it even though Obsidian tolerates them; quote them as a YAML list:
  `sources: ["[[a]]", "[[b]]"]`.
