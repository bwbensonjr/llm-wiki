# Proposal

## Why

Published summary pages hide the source URL and captured Markdown path in front matter, leaving readers without a direct route to verify the summary. Exposing those existing fields makes the source and its immutable capture accessible from the page.

## What Changes

- Display a `Source` link to a summary's HTTP(S) `source:` URL.
- Display a `Markdown` link to the immutable twin identified by `raw:`, using its GitHub file view on `main`.
- Place the links near the summary title and metadata, with each link omitted independently when its field is missing or unsuitable for a public URL.
- Apply this through the publishing layer without rewriting knowledge pages or turning raw twins into Quartz pages.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

- `wiki-publishing`: render summary provenance links from existing front matter while retaining the wiki-only site boundary.

## Impact

The Quartz build overlay will gain a small component and layout customization, wired through `scripts/build-site.sh`. The links use the existing repository at `https://github.com/bwbensonjr/llm-wiki`; no new service or dependency is required. Existing summaries, raw twins, ingestion workflows, and front-matter schemas remain unchanged.
