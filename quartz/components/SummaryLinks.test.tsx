import assert from "node:assert/strict";
import { test } from "node:test";
import { render } from "preact-render-to-string";
import SummaryLinks, { summaryLinks } from "./SummaryLinks";
import { QuartzComponentProps } from "./types";

const base = "https://github.com/bwbensonjr/llm-wiki/blob/main/";
const valid = {
  type: "summary",
  source: "https://example.org/doc?q=1#part",
  raw: "raw/twin.md",
};

test("links preserve source identity and encode twin path segments", () => {
  assert.deepEqual(summaryLinks(valid), [
    { label: "Source", href: valid.source },
    { label: "Markdown", href: base + "raw/twin.md" },
  ]);
  assert.equal(
    summaryLinks({ ...valid, source: "http://example.org/x" })[0].href,
    "http://example.org/x",
  );
  assert.equal(
    summaryLinks({ type: "summary", raw: "raw/a b#c?.md" })[0].href,
    base + "raw/a%20b%23c%3F.md",
  );
});

test("ineligible fields omit only their own link", () => {
  for (const source of [
    undefined,
    "",
    42,
    {},
    "inbox-files/a.pdf",
    "javascript:alert(1)",
    "https://",
    "https://bad host/x",
  ]) {
    assert.deepEqual(summaryLinks({ ...valid, source }), [
      { label: "Markdown", href: base + valid.raw },
    ]);
  }
  for (const raw of [
    undefined,
    "",
    42,
    {},
    "/raw/a.md",
    "wiki/a.md",
    "raw/../a.md",
    "raw/./a.md",
    "raw//a.md",
    "raw/a\\b.md",
    "raw/a.pdf",
  ]) {
    assert.deepEqual(summaryLinks({ ...valid, raw }), [
      { label: "Source", href: valid.source },
    ]);
  }
  for (const type of [undefined, "entity", "concept", "analysis"]) {
    assert.deepEqual(summaryLinks({ ...valid, type }), []);
  }
});

test("component renders ordered anchors or no row", () => {
  const Component = SummaryLinks();
  const html = render(
    <Component
      {...({
        fileData: { frontmatter: valid },
      } as unknown as QuartzComponentProps)}
    />,
  );
  assert.match(html, /class="summary-links"/);
  assert.ok(html.indexOf(">Source</a>") < html.indexOf(">Markdown</a>"));
  for (const frontmatter of [
    {},
    { type: "summary" },
    { ...valid, type: "entity" },
  ]) {
    assert.equal(
      render(
        <Component
          {...({
            fileData: { frontmatter },
          } as unknown as QuartzComponentProps)}
        />,
      ),
      "",
    );
  }
});
