# Design

## Context

See proposal.md for motivation. `quartz.config.ts` configures the pinned Quartz v4.5.2 checkout, but `scripts/build-site.sh` currently overlays only that config. The default checkout layout renders title, date, reading time, and tags. Front matter retains custom fields, so `type`, `source`, and `raw` are already available to a display component. The build reads only `wiki/`; `raw/` is intentionally outside the content root. Some historical sources are local paths, which cannot become useful public links.

## Goals / Non-Goals

**Goals:** Keep provenance display centralized in the publishing layer, work with existing metadata, and preserve the wiki-only content boundary.

**Non-Goals:** Change ingestion, rewrite summary bodies, publish twin content through Quartz, repair historical metadata, or provide direct Markdown downloads. `Markdown` means GitHub's file view of the captured twin, not the summary's own Markdown.

## Decisions

### Add a small tracked Quartz overlay

Store a summary-link component under a repository-owned overlay directory such as `quartz/components/`, plus a root `quartz.layout.ts`. Extend the build script to copy these into the pinned checkout alongside the config before building. Insert the component after `ContentMeta` in the content-page layout; retain the existing layout elsewhere. Keep any styling local and minimal, using normal link styles and a wrapping row.

Editing `.quartz/` alone would be lost on a fresh checkout. Inserting links through authored Markdown would revise write-once summaries and duplicate presentation across the corpus. A display component avoids both problems.

### Derive independent links from front matter

Render only when `type` equals `summary`. Check field types before processing them. Accept absolute HTTP(S) source URLs, retaining the recorded value for the href after validation. Validate `raw` as a relative forward-slash path under `raw/`, ending in `.md`, with no empty, dot, dot-dot, or backslash segments. Encode each path segment before appending it to the fixed GitHub `blob/main/` base. Do not read twins at build time or introduce a raw-layer existence scan.

If either field is ineligible, omit that link independently; omit the entire row if neither survives. Local source paths remain recorded metadata but receive no invented public destination. Use ordinary anchors and the default browsing context, consistent with page navigation.

### Use the repository's main-branch file view

Keep the GitHub repository URL and `main` ref in one publishing configuration location. This matches the existing main-branch Pages deployment and provides a readable view rather than forcing a download. Commit-pinned URLs would require additional build metadata; a raw-content endpoint would change the agreed browsing experience. Twins are immutable by convention, making the main-branch view appropriate.

## Risks / Trade-offs

- GitHub access or future repository relocation can affect the twin link. Mitigation: centralize the repository base; do not copy raw content into the site.
- An invalid but syntactically eligible path can point at a missing file. Mitigation: validate representative rendered hrefs against tracked twins during implementation verification; corpus integrity remains separate from rendering.
- A tracked layout can drift from future Quartz defaults. Mitigation: preserve the pinned layout with one small insertion and review it when upgrading Quartz.
- Legacy local sources have no public source link. Mitigation: retain the independent Markdown link where available, without rewriting source identity.

## Migration Plan

No content migration is required. Build and inspect representative summary and non-summary output, then deploy through the existing Pages workflow when the implementation is committed and pushed. Reverting the overlay and build wiring restores the previous layout without changing wiki or raw content.
