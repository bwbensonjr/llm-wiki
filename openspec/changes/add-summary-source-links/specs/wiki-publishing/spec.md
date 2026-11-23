# wiki-publishing Delta

## ADDED Requirements

### Requirement: Summary provenance links

Published pages with front-matter `type: summary` SHALL display links labeled `Source` and `Markdown` near the title and metadata when their respective destinations are eligible. Other page types SHALL NOT display these links. Rendering SHALL use existing metadata without modifying knowledge pages or raw twins.

#### Scenario: Summary with both destinations

- **WHEN** a summary has an HTTP(S) `source:` URL and a repository-relative Markdown twin path under `raw/`
- **THEN** its published page displays `Source` followed by `Markdown` near the title and metadata
- **AND** both links are ordinary keyboard-accessible hyperlinks on desktop and mobile

#### Scenario: Other page types

- **WHEN** an entity, concept, analysis, index, or log page is published
- **THEN** the summary provenance links are absent

### Requirement: Source destination eligibility

The `Source` link SHALL target the HTTP(S) URL recorded in `source:` without identity rewriting. Missing, empty, malformed, local-path, and non-HTTP(S) values SHALL cause only the `Source` link to be omitted, without failing the build or rendering a placeholder.

#### Scenario: Original URL is retained

- **WHEN** a summary records `source: https://www.ias.edu/sites/default/files/library/UsefulnessHarpers.pdf`
- **THEN** `Source` links to that exact URL

#### Scenario: Source is local or unusable

- **WHEN** a summary's `source:` is absent, empty, malformed, a local path, or a non-HTTP(S) URL
- **THEN** no `Source` link is displayed
- **AND** an eligible `Markdown` link is still displayed

### Requirement: Markdown twin destination

The `Markdown` link SHALL open the GitHub file view under `https://github.com/bwbensonjr/llm-wiki/blob/main/` for the repository-relative Markdown path in `raw:`. URL construction SHALL encode path segments and preserve directory separators. Missing or invalid paths, paths outside `raw/`, and traversal paths SHALL omit only this link. Twins SHALL remain excluded from Quartz pages and build content.

#### Scenario: Twin file view

- **WHEN** a summary records `raw: raw/2026-11-23-usefulnessharpers.md`
- **THEN** `Markdown` links to `https://github.com/bwbensonjr/llm-wiki/blob/main/raw/2026-11-23-usefulnessharpers.md`
- **AND** no Quartz page is generated from that twin

#### Scenario: URL encoding

- **WHEN** an eligible twin path contains spaces or URL-reserved characters in a filename
- **THEN** the GitHub link encodes those characters as path content rather than query strings or fragments

#### Scenario: Missing or invalid twin path

- **WHEN** `raw:` is absent, empty, non-string, absolute, outside `raw/`, contains traversal segments, or does not name a Markdown file
- **THEN** no `Markdown` link is displayed
- **AND** an eligible `Source` link is still displayed

#### Scenario: Neither destination is eligible

- **WHEN** a summary has no eligible source URL or twin path
- **THEN** no provenance link row or empty placeholder is displayed
- **AND** the page still builds successfully
