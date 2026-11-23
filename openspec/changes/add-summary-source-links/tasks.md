# Tasks

## 1. Summary link rendering

- [x] 1.1 Add a tracked Quartz summary-link component with centralized GitHub repository/ref configuration and independent source/twin eligibility checks. Verify focused cases for HTTP(S), local and malformed sources, absent and non-string fields, encoded twin filenames, traversal rejection, and non-summary pages.
- [x] 1.2 Add the tracked layout overlay, placing the component after content metadata and retaining the pinned default layout otherwise. Verify rendered summary output has the exact labels `Source` and `Markdown` in that order, and produces no empty row when both links are absent.

## 2. Build integration

- [x] 2.1 Extend `scripts/build-site.sh` to overlay the tracked layout and component files before the Quartz build. Verify the overlay works with a fresh pinned checkout as well as a reused checkout, with `--directory` still pointing exclusively at `wiki/`.
- [x] 2.2 Update publishing documentation and comments to describe the additional customization surfaces and GitHub twin links. Verify documented paths match the overlay and explain why raw twins still are not Quartz content.

## 3. Integrated verification

- [x] 3.1 Run `bash scripts/build-site.sh` and inspect the Flexner summary's generated HTML: confirm its exact original PDF URL and GitHub twin URL, and confirm a representative non-summary page has neither provenance link. Verify no raw-derived page or copied raw twin is in the output and no content file under `wiki/` or `raw/` changed.
- [x] 3.2 Preview the generated summary on desktop and mobile widths; verify link placement, keyboard focus, wrapping, and navigation to both destinations. Confirm generated artifacts remain gitignored with `git status --short`.

Verification note: component tests, TypeScript, generated HTML inspection, and builds using both fresh and reused pinned checkouts passed. The build invokes Quartz via its existing npm script to avoid npx package resolution. Task 3.2 verified through native Chrome controls: desktop and responsive 375px/320px layouts keep the Source and Markdown links readable below metadata; Tab reaches Source then Markdown, and Enter activates Markdown. Source opens the original nine-page IAS PDF; Markdown opens the expected twin on GitHub. Generated artifacts remain gitignored.
