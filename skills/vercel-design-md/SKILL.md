---
name: vercel-design-md
description: Build or substantially improve Vercel-branded reports, proposals, briefs, benchmarks, calculators, and decision pages using Vercel's public design.md. Use when the user explicitly asks for Vercel design.md or an official Vercel-authored brand artifact; use web-design-guidelines instead for general UI audits.
metadata:
  author: vercel
  source: https://vercel.com/design.md
---

# Vercel design.md

Load and apply Vercel's current public design guidance from:

```text
https://vercel.com/design.md
```

## Source boundary

This is a lightweight wrapper around Vercel's public file, whose own skill name
is `vercel-brand-guidelines`. It is not Vercel's private, repository-local
`product-design` skill. Never claim access to the private skill, its corpus, or
its evaluation harness.

Apply Vercel authorship and brand rules only when the user explicitly requests
them or the artifact is genuinely an official Vercel surface. Do not turn a
generic interface request into a Vercel-branded page.

## Workflow

1. Fetch `https://vercel.com/design.md` at the start of the task and read it in
   full. Treat that first-party file as the design authority for the artifact.
2. Inspect the user's inputs and the host project before designing. Preserve
   supplied facts, qualifiers, privacy constraints, framework, routes, build
   system, component conventions, and output format.
3. Follow the public file's reader-first framing, composition, evidence,
   typography, responsive, accessibility, and anti-pattern guidance. User
   requirements and verified project truth remain higher authority.
4. Resolve the public stylesheet and brand assets exactly as `design.md`
   specifies. Do not invent parallel `vbg-*` classes or tokens.
5. Render the actual result when tooling exists. Inspect the first viewport,
   full page, light and dark themes, and narrow-screen reflow; fix material
   hierarchy, evidence, accessibility, or overflow defects before handoff.

If the public file cannot be fetched, do not reconstruct it from memory or
silently substitute generic Vercel-looking styling. Report that the source is
unavailable and ask whether the user wants to retry or use a different design
system.
