# Design

## Context

`wiki_ingest.convert._acquire()` already returns the first non-stub conversion in memory. `capture()` then assigns a dated path, localizes Jina images, adds provenance front matter, and writes the raw twin. `wiki_ingest.cli` also dispatches the offline inbox commands. Both wiki workflows use that CLI and consume its JSON directly. The public package boundary fits between acquisition and the wiki writer.

## Goals / Non-Goals

The first release supports library callers and shell callers with one converter pipeline. The wiki cutover requires a fresh installation to satisfy the existing `wiki-capture` contract. Batch scheduling, corpus authoring, new converter routes, and dependency extras are outside this release.

## Decisions

### Expose an in-memory conversion API

Release the MIT-licensed `source-ingest` distribution and command from the public `bwbensonjr/source-ingest` repository. The `source_ingest` Python package exposes:

- `convert(source, *, source_url=None)` returns a typed result with `markdown`, `title`, `source`, `converter`, `detected_type`, and `acquired_via`, plus optional `fetched_from` and `local_copy`. A caller can pass a URL, a string path, or a path object. `source_url` associates a local file with an original HTTP(S) URL.
- `canonical_source(source)` provides the existing offline identity rule. Fallback URLs affect `fetched_from`, while the requested source determines `source`. Preserve the supplied original URL for manual copies and the canonical watch URL for normal YouTube conversion.
- `localize_images(result, *, assets_dir, link_prefix)` applies the existing Jina image filter and rewrite to a successful conversion result. It returns rewritten Markdown and a kept/skipped report. The wiki can choose its unique raw twin name before calling it.

Expose public conversion exceptions with a message and, where available, the attempted steps and best known title. Keep converter-specific objects and request/session injection internal so backend swaps can preserve the public contract. Returning Markdown in memory lets consumers choose their own persistence, and the image helper keeps output paths under caller control.

### Ship a standalone CLI over that API

The package registers `source-ingest SOURCE`. The default streams the Markdown body to stdout. `--format json` produces one document with the same result fields, omitting inapplicable optional fields. `--source-url URL` uses the local-copy API. `--canonical` runs the offline identity operation and prints the identity as a line, or `{"source": ...}` in JSON mode.

`--assets-dir DIR` opts into image localization for eligible Jina output. The command uses links relative to its working directory, so the documented example redirects Markdown to a file in that directory. In JSON mode the response includes the optional `images` report. In text mode the report goes to stderr and stdout remains suitable for redirection. Conversion failures emit diagnostics on stderr with a nonzero exit status. Usage errors also go to stderr. A shared Python entry point gives the two interfaces the same routing, conversion, and provenance semantics.

### Keep storage, inbox policy, and compatibility in `llm-wiki`

The wiki imports the package API directly. Its adapter keeps raw twin slug and date selection, suffixes for filename collisions, front matter, asset paths, and existing `wiki-capture` options and JSON. It calls the image helper by default only for Jina results and honors `--no-images`. Inbox parsing, drop naming and resolution, library proxy links, duplicate decisions, and authoring remain wiki workflows. Share title and DOI parsing where the converter and adapter need the same rules, while keeping the date-based naming policy in the wiki.

Use existing converter defaults and backend dependencies for the first release. Document Jina and Unpaywall configuration, Ghostscript for PostScript, and Docling model caches in the package. Keep the library proxy configuration in wiki documentation. The wiki passes no additional acquisition policy to the package.

## Risks / Trade-offs

- **Identity or output can drift during extraction.** Run parity fixtures for YouTube identity, fallback provenance, manually supplied files with and without an extracted title, collision suffixes, and image reports. Compare the adapter's Markdown, front matter, JSON, and exit behavior with the current command.
- **An editable checkout can hide a broken distribution.** Build the wheel from the new repository and test imports and the CLI from a clean environment outside both checkouts. Verify the wiki also installs from its committed lockfile.
- **The first release carries the PDF stack for every install.** Retain the current dependency set during migration so all existing routes are available. Route-specific extras can be evaluated once the baseline release is working.
- **A private dependency can fail on an unattended runner.** Check that the runner can fetch the pinned Git revision during setup and run the offline inbox and identity commands afterward.

## Migration Plan

1. Extract the in-memory conversion boundary in `llm-wiki` and establish compatibility fixtures before moving the implementation.
2. Work in a separate checkout to build the package, move backend tests, and verify the published interfaces and wheel. Tag the first validated revision through the new repository's release workflow.
3. Point `llm-wiki` at the exact Git revision in `pyproject.toml` and `uv.lock`. Switch the adapter to the installed API and remove its duplicate backend implementation after the same parity checks pass. Release the package before merging this cutover.
4. Roll back a cutover regression by reverting the wiki integration change and its lockfile together. Historical raw twins and summary links require no data migration.

## Distribution

Attach the versioned wheel to the GitHub release and pin the Git revision in the wiki. Selection of a package index can follow consumer needs.
