"""Compatibility tests for the wiki's capture command and raw output."""

import json
from datetime import date
from pathlib import Path

import requests

from wiki_ingest import cli

from .conftest import FakeResponse, FakeSession

SOURCE = "https://example.org/article"


def test_web_capture_writes_images_under_the_unique_twin_stem(
    tmp_path, monkeypatch, capsys, png_bytes
):
    monkeypatch.chdir(tmp_path)
    diagram = "https://example.org/diagram.png"
    missing = "https://example.org/missing.png"
    markdown = f"# Test Article\n\n![Diagram]({diagram})\n![Unavailable]({missing})\n"
    session = FakeSession(jina_markdown=markdown, images={diagram: png_bytes})
    monkeypatch.setattr(requests, "head", session.head)
    monkeypatch.setattr(requests, "get", session.get)

    assert cli.main([SOURCE]) == 0
    first = Path(json.loads(capsys.readouterr().out)["raw_path"])
    assert cli.main([SOURCE]) == 0
    output = capsys.readouterr()
    payload = json.loads(output.out)

    date_prefix, slug = first.stem[:10], first.stem[11:]
    assert date.fromisoformat(date_prefix).isoformat() == date_prefix
    assert slug == "test-article"
    twin = first.with_stem(f"{first.stem}-2")
    image_path = f"assets/{twin.stem}/img-1.png"
    assert output.err == ""
    assert payload == {
        "raw_path": str(twin),
        "source": SOURCE,
        "converter": "jina",
        "detected_type": "text/html",
        "title": "Test Article",
        "acquired_via": "primary",
        "images": {
            "kept": [{"src": diagram, "path": image_path}],
            "skipped": [{"src": missing, "reason": "download-failed: status 404"}],
        },
    }
    assert (twin.parent / image_path).read_bytes() == png_bytes
    assert twin.read_text() == (
        f"---\nsource: {SOURCE}\nfetched-at: {date_prefix}\nconverter: jina\n"
        "acquired-via: primary\n---\n\n"
        + markdown.replace(diagram, image_path)
    )
    assert f"assets/{first.stem}/img-1.png" in first.read_text()


def test_fallback_capture_records_requested_and_fetched_urls(tmp_path, monkeypatch, capsys):
    monkeypatch.chdir(tmp_path)
    source = "https://arxiv.org/abs/2601.01234"
    fallback = "https://arxiv.org/pdf/2601.01234"
    session = FakeSession(jina_markdown="Title: Just a moment...\n\nMarkdown Content:\n")

    def get(url, **kwargs):
        if url == f"https://r.jina.ai/{fallback}":
            return FakeResponse(text="# Open Copy\n\nArticle text.\n")
        return session.get(url, **kwargs)

    monkeypatch.setattr(requests, "head", session.head)
    monkeypatch.setattr(requests, "get", get)
    assert cli.main([source, "--no-images"]) == 0
    output = capsys.readouterr()
    payload = json.loads(output.out)

    assert output.err == ""
    assert payload["source"] == source
    assert payload["fetched_from"] == fallback
    assert payload["acquired_via"] == "url-rewrite"
    assert "images" not in payload
    twin = Path(payload["raw_path"])
    assert f"source: {source}\n" in twin.read_text()
    assert f"fetched-from: {fallback}\n" in twin.read_text()


def test_acquisition_failure_leaves_raw_directory_absent(tmp_path, monkeypatch, capsys):
    monkeypatch.chdir(tmp_path)
    session = FakeSession(jina_markdown="Title: Just a moment...\n\nMarkdown Content:\n")
    monkeypatch.setattr(requests, "head", session.head)
    monkeypatch.setattr(requests, "get", session.get)
    assert cli.main([SOURCE]) == 1
    output = capsys.readouterr()
    payload = json.loads(output.err)

    assert output.out == ""
    assert payload["source"] == SOURCE
    assert "stub" in payload["error"]
    assert payload["attempts"][0]["step"] == "primary"
    assert payload["title"] is None
    assert not Path("raw").exists()


def test_wiki_can_skip_eligible_images(tmp_path, monkeypatch, capsys):
    monkeypatch.chdir(tmp_path)
    diagram = "https://example.org/diagram.png"
    markdown = f"# Illustrated Article\n\n![Diagram]({diagram})\n"
    session = FakeSession(jina_markdown=markdown)

    def get(url, **kwargs):
        assert url != diagram, "wiki-capture downloaded an image with --no-images"
        return session.get(url, **kwargs)

    monkeypatch.setattr(requests, "head", session.head)
    monkeypatch.setattr(requests, "get", get)

    assert cli.main([SOURCE, "--no-images"]) == 0
    payload = json.loads(capsys.readouterr().out)
    assert "images" not in payload
    assert markdown in Path(payload["raw_path"]).read_text()
    assert not Path("raw/assets").exists()


def test_youtube_canonical_cli_remains_offline(tmp_path, monkeypatch, capsys):
    monkeypatch.chdir(tmp_path)

    def unexpected_fetch(*args, **kwargs):
        raise AssertionError("canonical mode attempted acquisition")

    monkeypatch.setattr(cli, "capture", unexpected_fetch)
    monkeypatch.setattr(requests, "head", unexpected_fetch)
    monkeypatch.setattr(requests, "get", unexpected_fetch)

    assert cli.main(["--canonical", "https://youtu.be/dQw4w9WgXcQ?si=example"]) == 0
    output = capsys.readouterr()
    assert json.loads(output.out) == {
        "source": "https://www.youtube.com/watch?v=dQw4w9WgXcQ"
    }
    assert output.err == ""
    assert list(tmp_path.iterdir()) == []
