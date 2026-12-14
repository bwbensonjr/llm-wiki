# Extract reusable source ingestion

## Why

`llm-wiki` already converts web pages, PDFs, PostScript, YouTube transcripts, and local documents to Markdown. Shipping that conversion code as a standalone Python package lets other projects reuse the same routing, fallbacks, and diagnostics without adopting the wiki's storage or authoring workflow.

## What Changes

- Move source detection, conversion, fallback acquisition, stub rejection, YouTube URL identity, and mechanical image localization into a separate repository that builds an installable Python package.
- Deliver a public Python API with structured results and errors, and a standalone CLI with Markdown and JSON output. Both use the same conversion pipeline.
- Keep `wiki-capture` in `llm-wiki` as the adapter that writes immutable raw twins, manages their asset paths, and provides the offline inbox commands. Interactive and unattended ingestion continue to use its existing command and JSON contract.
- Release the standalone package before switching the wiki to a pinned dependency. Verify the installed package from a directory outside either checkout.

## Capabilities

### New Capabilities

- **`source-conversion`** covers standalone installation, acquisition and conversion through the Python API and CLI, source provenance, failure reporting, and caller-directed image localization.

### Modified Capabilities

## Impact

The extraction affects `wiki_ingest/`, `pyproject.toml`, `uv.lock`, and the capture tests and setup documentation. The new repository owns backend dependencies and package release checks. The wiki owns raw twin and queue behavior, along with its integration tests. Existing raw twins and source identities require no migration.
