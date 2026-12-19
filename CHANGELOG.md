# Changelog

## Unreleased — 2026-12-19

- Grok free-tier workflow test documented in
  `examples/grok-imagine-workflow.md`: character reference generated in
  Grok and attached for shot 2; face, wardrobe and prop held in one
  test, gaze direction flipped. README and workflow evidence tables
  updated; Grok video and Kling/Runway guidance remain untested.

## 0.2.0 — 2026-12-14

Driven by the 2026-12-14 live test: text-only locks failed across
shots; a character reference image held the face in one retest.

### Compiler
- Generation prompts and director notes strictly separated; beat
  meta-language can no longer leak into prompts (asserted in code,
  covered by tests).
- Beat sequences rebuilt for any shot count (hook → setup → turn →
  build → climax → payoff arc; the v0.1 bug that put Setup at shot 5
  of 6 is gone and regression-tested).
- Four locks repeated verbatim every shot: character, wardrobe,
  scene, prop (wardrobe/prop are new).
- Lighting wording derived from style/scene; night/neon scenes no
  longer emit "natural light".
- Dialogue and subtitle as separate per-shot fields; subtitles are
  post-production, never burned in.
- First-frame / last-frame notes and per-shot generation instructions.
- Expanded negative prompt (readable text, signage lettering, hands,
  face morphing, wardrobe/prop transformation, …).

### Workflow & QA
- Reference-image workflow is now a required, printed step:
  character reference → scene reference → attach to every shot →
  frame-check → re-roll drift from the reference.
- Character and scene reference prompts generated in every pack.
- Per-shot QA scoring checklist (0–2 per item, re-roll rules).
- Failure-recovery playbook (`--recovery`), bilingual.
- Validation warnings: missing/thin locks, missing reference image,
  missing per-shot actions, dialogue gaps, short last shot, long
  totals, bad aspect ratio, style contradictions. `--strict` fails
  on warnings.

### Presets
- Six genre templates (comeback, suspense, healing, workplace,
  period, scifi) with 6-shot action skeletons and opening-hook
  libraries, bilingual. `--list-genres`.
- Tool presets (generic/grok/kling/runway) as generic guidance,
  explicitly not individually tested, no invented vendor syntax.

### Docs & examples
- README rewritten around the evidence table; honesty correction
  from earlier on 2026-12-14 retained and strengthened.
- `docs/workflow.md`, `docs/qa-and-recovery.md`,
  `docs/client-delivery.md`.
- Examples regenerated with the new compiler; new
  `examples/reference-workflow.md` documenting the test.
- JSON schema v2 (`schema_version: 2`); v0.1 Python/CLI calls remain
  compatible.

### Known limitations (unchanged honesty)
- One reference-image retest succeeded; other tools/genres and
  multi-character scenes are untested.
- Backwards-ticking motion and audio unverified.
- Gibberish signage persisted despite negative prompts in testing.

## 0.1.0 — 2026-12-13

Initial release: one idea → ≤10s shots, character/scene locks,
per-shot `--action`, Markdown/JSON, English/Chinese headings.
Face-lock wording corrected on 2026-12-14 after live testing
(commit 608fd3a).
