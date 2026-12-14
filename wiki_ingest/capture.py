"""Write immutable raw twins from the standalone converter results."""

from dataclasses import dataclass
from datetime import date
from pathlib import Path

from source_ingest import convert, slugify
from source_ingest import localize_images as download_images


@dataclass
class CaptureResult:
    raw_path: Path
    converter: str
    detected_type: str
    title: str
    images: dict | None
    # What the twin records as `source:` - the filed string, except for routes
    # that canonicalize it (YouTube collapses every share-link form to one URL),
    # or the original URL given with `--source-url` for a hand-fetched copy.
    source: str
    # Which acquisition step produced the content, and the URL actually fetched
    # when it differs from `source`.
    acquired_via: str
    fetched_from: str | None
    local_copy: str | None


def _unique_path(raw_dir, date, slug):
    """Choose the next available date-and-title filename."""
    base = raw_dir / f"{date}-{slug}.md"
    if not base.exists():
        return base
    n = 2
    while True:
        candidate = raw_dir / f"{date}-{slug}-{n}.md"
        if not candidate.exists():
            return candidate
        n += 1


def capture(
    source,
    raw_dir="raw",
    today=None,
    localize_images=True,
    source_url=None,
):
    """Write an immutable raw twin after successful conversion and localization."""
    result = convert(source, source_url=source_url)
    slug = slugify(result.title) or "untitled"
    captured_on = (today or date.today()).isoformat()

    raw_dir = Path(raw_dir)
    raw_dir.mkdir(parents=True, exist_ok=True)
    path = _unique_path(raw_dir, captured_on, slug)

    # The twin's unique stem determines the asset paths written into its Markdown.
    markdown = result.markdown
    images = None
    if localize_images and result.converter == "jina":
        stem = path.stem
        markdown, report = download_images(
            result, assets_dir=raw_dir / "assets" / stem, link_prefix=f"assets/{stem}"
        )
        images = report.as_dict()

    front_matter = (
        "---\n"
        f"source: {result.source}\n"
        f"fetched-at: {captured_on}\n"
        f"converter: {result.converter}\n"
        f"acquired-via: {result.acquired_via}\n"
        + (f"fetched-from: {result.fetched_from}\n" if result.fetched_from else "")
        + (f"local-copy: {result.local_copy}\n" if result.local_copy else "")
        + "---\n\n"
    )
    # Write only after a successful in-memory conversion (all-or-nothing).
    path.write_text(front_matter + markdown, encoding="utf-8")

    return CaptureResult(
        raw_path=path,
        converter=result.converter,
        detected_type=result.detected_type,
        title=result.title,
        images=images,
        source=result.source,
        acquired_via=result.acquired_via,
        fetched_from=result.fetched_from,
        local_copy=result.local_copy,
    )
