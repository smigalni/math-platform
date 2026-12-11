# Exercise storage format – R1 pilot

- **Status:** First technical implementation
- **Date:** 11 December 2026
- **Shared contract:** `smigalni/math-platform/schemas/exercise.schema.json`
- **Pilot content owner:** `smigalni/matte`

## Decision

The first version uses Markdown files with YAML front matter for individual exercises. JSON Schema validates the parsed front matter. Figures are stored as separate SVG/PNG assets and referenced by relative path.

No database is introduced in this phase. Git is the version history; the stable exercise ID remains unchanged when a reviewed version is edited. A materially changed or adapted task receives its own ID and uses `derived_from` to point to its source task.

## Ownership

- MathPlatform owns the shared metadata contract, quality vocabulary and future indexing/search tools.
- The relevant book repository owns authoritative exercise text, answer, solution and figure assets.
- Original source documents remain in the source archive unchanged.
- Teaching collections refer to exercise IDs and versions; they do not copy authoritative exercise content.

## Required handling

1. Parse YAML front matter and validate it against the shared JSON Schema.
2. Keep prompt, answer and solution as separate fields.
3. Record source ID, source type and precise page/task anchor whenever available.
4. Record rights status. Unknown or restricted rights prevent publication or commercial distribution.
5. AI/chat-generated exercises start as `not_checked`.
6. Keep student-specific performance observations outside the general exercise file. Teaching evidence may contain anonymized, general observations only.
7. Do not expose answer/solution in student-facing builds. Teacher-only content must be excluded from the student build at build time, not merely hidden with CSS or client-side controls.

## R1 proof of format

A synthetic example has been added at:

`smigalni/matte/exercises/r1/_examples/EXAMPLE-R1-ALG-0001.md`

It demonstrates the metadata shape only. It is not a source exercise and is not approved for teaching.

## Not implemented yet

- Bulk extraction/import from the R1 source inventory.
- Automated schema validation in CI.
- Search index or user interface.
- Teacher/student build separation.
- Rights review of the two external VGS papers and other third-party material.

These are deliberate next steps; the current commit establishes the data contract and a single example, not a completed searchable bank.
