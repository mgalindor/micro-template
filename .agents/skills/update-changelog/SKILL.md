---
name: update-changelog
description: "Rules and structure to add, write, or update entries in the changelog. "
metadata:
    type: skill
    version: "1.1.0"
    updated-at: "2026-12-15"
    author:
      name: "Miguel Galindo Rodriguez"
      email: "mgldrz@gmail.com"
---

## Critical Patterns

### Before Writing

Check the git log to find the previous released version and verify what actually changed since then. Base the entries and the version bump on those verified changes, not on assumptions.

### Goal: Readable by Humans, Fast

The changelog is for humans scanning quickly, not a technical diff. Every entry must be understandable in a few seconds, without needing to read the code.

- Write in plain, simple language: what changed from the reader's point of view, not how it was implemented.
- Skip fine implementation details (internal refactors, library internals, exact flags/lines changed).
- When a specific class, function, endpoint, or field was deprecated, renamed, or removed, name it — that one detail helps readers find what affects them, even though the rest of the entry stays simple.

### Format (Keep a Changelog)

- One `## [x.y.z] - YYYY-MM-DD` heading per version, newest first, right below the intro paragraph.
- Group entries under category subheadings, only the ones that apply: `Added`, `Changed`, `Fixed`, `Removed`, `Deprecated`, `Security`.
- Each entry is a single concise bullet, no multi-line explanations. Prefer: `` `scope`: short statement. `` Avoid repeating implementation details already visible in the diff.
- Keep the version in the changelog header in sync with the version field in the project root manifest (e.g. `package.json`).

### Version Bump (SemVer)

Follow SemVer strictly, based on the verified changes. If the user requests a bump that conflicts with SemVer, point it out and confirm before changing files.

## Document

- **Template**: See [assets/template-changelog-entry.md](assets/template-changelog-entry.md) for the structure of a new version entry.
