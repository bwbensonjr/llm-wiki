import { QuartzComponentConstructor, QuartzComponentProps } from "./types";

const repositoryFileBase = "https://github.com/bwbensonjr/llm-wiki/blob/main/";

export function summaryLinks(frontmatter: Record<string, unknown> = {}) {
  if (frontmatter.type !== "summary") return [];

  const links: { label: string; href: string }[] = [];
  const source = frontmatter.source;
  if (typeof source === "string" && /^https?:\/\/\S+$/i.test(source)) {
    try {
      const url = new URL(source);
      if (url.hostname) links.push({ label: "Source", href: source });
    } catch {
      // A malformed source has no public destination.
    }
  }

  const raw = frontmatter.raw;
  if (
    typeof raw === "string" &&
    raw.startsWith("raw/") &&
    raw.endsWith(".md")
  ) {
    const segments = raw.split("/");
    if (
      segments.every(
        (part) => part && part !== "." && part !== ".." && !part.includes("\\"),
      )
    ) {
      links.push({
        label: "Markdown",
        href: repositoryFileBase + segments.map(encodeURIComponent).join("/"),
      });
    }
  }
  return links;
}

export default (() => {
  function SummaryLinks({ fileData }: QuartzComponentProps) {
    const links = summaryLinks(fileData.frontmatter);
    if (!links.length) return null;
    return (
      <p class="summary-links">
        {links.map(({ label, href }) => (
          <a key={label} href={href} class="external">
            {label}
          </a>
        ))}
      </p>
    );
  }

  SummaryLinks.css = `
.summary-links {
  display: flex;
  flex-wrap: wrap;
  gap: 0.5rem 1rem;
  margin: 0.5rem 0 1rem;
}
.summary-links a:focus-visible {
  outline: 2px solid var(--secondary);
  outline-offset: 3px;
}
`;
  return SummaryLinks;
}) satisfies QuartzComponentConstructor;
