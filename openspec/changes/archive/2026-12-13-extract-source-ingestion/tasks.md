# Tasks

## 1. Establish the conversion boundary in `llm-wiki`

- [x] 1.1 Add compatibility tests for `wiki-capture` covering success and failure JSON, raw naming and front matter, fallback and manual provenance, canonical YouTube identity, localized image paths and skips, and the offline inbox commands. Run the wiki suite against the current implementation.
- [x] 1.2 Extract an in-memory conversion result and caller-directed localization from the raw twin writer. Verify the existing conversion tests and the CLI compatibility tests still pass.

## 2. Deliver the separate ingestion package

- [x] 2.1 Set up the separate Python project with the existing converter dependency set, move the converter modules and their tests, and verify that the backend suite runs from that checkout without `llm-wiki` on the import path. Use package-owned fixtures that can ship with the new project.
- [x] 2.2 Expose the documented Python API. Exercise URL and local file inputs, fallback and manual provenance, offline canonicalization, structured failures, and explicit image localization in tests of the public API.
- [x] 2.3 Add the CLI over the API. Verify default Markdown, JSON output, `--source-url`, `--canonical`, `--assets-dir`, and nonzero failures with clean stdout. Include API and CLI examples, backend prerequisites and settings, and output path rules in the package documentation.
- [x] 2.4 Build the wheel and install it in a fresh environment outside both checkouts. Convert a local HTML fixture with the installed API and CLI, verify their Markdown agrees, and tag the validated package revision at the chosen remote after resolving the package name, repository visibility, and license.

## 3. Adopt the released package in `llm-wiki`

- [x] 3.1 Pin the validated package revision and refresh the wiki lockfile. Switch the adapter to the public API, remove the local converter copy and direct backend declarations that moved to the package, and verify that wiki-owned code and tests import only the package's public interfaces.
- [x] 3.2 Update the wiki setup documentation to explain the new dependency and link to the package's backend setup. Verify that a clean `uv sync --locked` works with the intended unattended runner's repository access.
- [x] 3.3 Run the wiki suite from the clean installation. Verify `wiki-capture` compatibility on fixture inputs through the same commands used by interactive and unattended ingestion, including `--pending`, `--drop-path`, `--canonical`, and capture of a local copy under its URL.
