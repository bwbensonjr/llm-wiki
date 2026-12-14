# source-conversion Specification

## Purpose

Convert URLs and local files to Markdown through an installable Python package with a public API and a command-line interface. Preserve source identity and acquisition details so callers can store and use the result in their own workflows.

## Requirements

### Requirement: Standalone installation

The project SHALL deliver a versioned Python distribution from a separate repository. Installation SHALL provide both the documented Python API and the CLI for use outside a wiki checkout.

#### Scenario: Package works in a fresh environment

- **WHEN** a consumer installs the released wheel in a clean Python environment outside both repositories
- **THEN** the consumer can import the public API, run the CLI, and convert a supported local document with each

### Requirement: Shared source conversion

The API and CLI SHALL use the same pipeline for a single HTTP(S) URL or local path. It SHALL preserve the wiki's existing converter routing, ordered acquisition fallbacks, stub detection, and YouTube transcript selection and formatting rules.

#### Scenario: Supported inputs produce equivalent content

- **WHEN** equivalent web, PDF, PostScript, YouTube video, or other supported document inputs are converted through both interfaces under the same conditions
- **THEN** the interfaces produce the same Markdown body, converter, and provenance

#### Scenario: An alternate copy succeeds

- **WHEN** the primary attempt returns a known stub and an eligible fallback returns readable content
- **THEN** conversion returns the fallback content and identifies the acquisition method and fallback URL

#### Scenario: YouTube conversion requires a transcript

- **WHEN** a YouTube URL identifies a video with no accessible transcript
- **THEN** both interfaces report the transcript failure without returning a description-only document

### Requirement: Python conversion result and provenance

The public Python API SHALL return Markdown and structured metadata including title, source identity, converter, detected type, and acquisition method. It SHALL include a distinct fetched URL or local copy path where applicable. Ordinary conversion SHALL return the result in memory without creating document or asset output files.

#### Scenario: Fallback URL is distinct from source identity

- **WHEN** an alternate URL supplies the Markdown for the requested work
- **THEN** the result identifies the requested source and records the alternate URL separately

#### Scenario: Local file is converted on behalf of its source URL

- **WHEN** a caller converts a local copy and supplies its original HTTP(S) URL
- **THEN** the result records the supplied URL as the source, the file path as the local copy, and manual acquisition as the method

#### Scenario: Original URL is paired with invalid input

- **WHEN** a caller supplies an original source URL with a remote input or supplies a value outside HTTP(S) as the original URL
- **THEN** conversion reports an input error without attempting acquisition

### Requirement: Offline source identity

The package SHALL provide the same source identity operation through the Python API and CLI without fetching or writing a document. It SHALL canonicalize recognized YouTube video links to the watch URL. It SHALL return other URLs and local paths as supplied.

#### Scenario: Share links for a video use one identity

- **WHEN** a caller passes a YouTube short link with tracking parameters to the identity operation
- **THEN** the caller receives the same canonical watch URL that conversion records

### Requirement: Command-line output

The standalone CLI SHALL emit Markdown to standard output by default and offer a JSON format for automation. Conversion JSON SHALL include the Markdown and the API's provenance fields. Diagnostic messages SHALL use standard error.

#### Scenario: Markdown can be piped to another program

- **WHEN** a source is successfully converted in the default CLI mode
- **THEN** standard output contains the Markdown body without wiki front matter or progress messages, and the command exits successfully

#### Scenario: JSON can drive automation

- **WHEN** the caller selects JSON output for a successful conversion
- **THEN** standard output is one JSON object with the Markdown and structured metadata

#### Scenario: CLI localizes images on request

- **WHEN** a caller requests image localization with a destination directory and JSON output for a Jina conversion
- **THEN** the CLI writes eligible images to that directory and returns rewritten Markdown with the kept/skipped report in the JSON result

### Requirement: Conversion failure diagnostics

The API SHALL raise a documented error for a conversion failure and include the acquisition attempts and best known title when available. The CLI SHALL return a nonzero exit status, leave standard output empty, and emit the error on standard error as text in Markdown mode or a JSON object in JSON mode.

#### Scenario: Every acquisition candidate fails

- **WHEN** the pipeline exhausts its candidates after learning a title
- **THEN** the API error and CLI JSON error carry the failure reason, attempted steps with their URLs and outcomes, and the title, with no document or asset output created

#### Scenario: A backend prerequisite is missing

- **WHEN** PostScript conversion requires an unavailable Ghostscript executable
- **THEN** the error identifies the missing prerequisite

### Requirement: Ordinary source access

Automatic acquisition SHALL stay within ordinary public or explicitly configured access. It SHALL treat bot checks as failed attempts and use Unpaywall only with an explicitly configured contact email. Authorization credentials and the contact email SHALL stay out of returned provenance and diagnostics.

#### Scenario: Acquisition encounters a bot check without an available copy

- **WHEN** the source presents a bot check and the eligible public fallback candidates fail
- **THEN** conversion reports acquisition failure

### Requirement: Caller-directed image localization

The package SHALL provide an explicit way to localize eligible web images after successful Jina Reader conversion. It SHALL use the caller's destination, rewrite the links for downloaded images, and report kept and skipped images. An individual download failure SHALL leave that image link remote and allow the document to be returned.

#### Scenario: Caller opts out by using default conversion

- **WHEN** a web page with content images is converted without requesting localization
- **THEN** the package returns the Markdown without downloading the images or creating an asset directory

#### Scenario: One image cannot be downloaded

- **WHEN** localization is requested after a successful conversion and one eligible image fails to download
- **THEN** the caller receives rewritten links for successful downloads, the original URL for the failed download, and a report of both outcomes
