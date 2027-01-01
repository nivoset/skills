# Audiobook production handoff

## Artifact contract

- **Canonical source:** original manuscript and exact SHA-256; do not commit private manuscript files into the skill repo.
- **Narration sidecar:** stable unit IDs, edition, chapter/scene hierarchy, exact raw text/source span and hashes, spoken-form overrides, speaker spans, performance direction, renderer mapping, status and exceptions. Source spans must round-trip to canonical units. A spoken form is not a manuscript correction. The engine must never narrate metadata or directions.
- **Pronunciation review queue:** contextual candidate and options, occurrence span, approved hint/phoneme, reason, evidence, status. Distinguish preferred brand names from pronunciation ambiguity; review after actual phonemizer/listening where possible.
- **Director plan:** book voice bible; chapter entry/change/exit state; scene and beat coverage; speaker attribution confidence; intended emotional arc and actual executable delivery control. Direction is contextual; preserve performance continuity. Use one consistent narrator unless user approves a cast or voice-switching audition.
- **Renderer:** exact model/voice IDs and configuration, canonical source plus approved override and resolved controls, per-unit cache identity, restart checkpoints, source hash, output hash, sample count, chapter boundaries and linked review evidence. Cache reuse requires exact relevant identity; rerender only changed units and their neighboring seams.
- **QA:** actual decoded audio, correct intended order/markers, omissions/repetitions, clarity, pronunciation (not only ASR score), emotional continuity, silence/peaks and localized pickup notes. Record independently replayed samples and explicitly identify what was not heard or verified.

## Portable preflight commands

Run with Python 3 standard library; no AI model, internet connection or manuscript rewrite is needed for deterministic preparation and validation. Use a new writable output directory for each source version. Actual pronunciation adjudication and emotional direction require evidence-informed review by the agent/reader; deterministic preparation is not a semantic approval.

```sh
python scripts/audiobook_prepare.py prepare manuscript.md --out preflight
python scripts/audiobook_prepare.py validate manuscript.md --plan reviewed-direction.json --lexicon reviewed-lexicon.json --sidecar preflight/narration-sidecar.json
```

The `prepare` command generates `narration-sidecar.json`, `narration-queue.csv`, `review-summary.md`, `direction-plan.template.json` and `pronunciation-lexicon.template.json`. Use `--plan` and `--lexicon` to compile a reviewed revision. The template is deliberately not an approved plan. Inspect the script's `--help` for supported inputs and precise flags; `--allow-draft` is for planning, not release approval. An executable render adapter is separate and must use the user's authorized installed TTS model. Review output `status` and issues before starting a full synthesis.

## Independent review assignment

A pronunciation editor resolves all candidate occurrences, explicitly including contextual homographs and fictional names. A book director reads the whole book, writes the voice bible and emotional chapter/scene progression, then annotates stable beats and speaker continuity. A listener challenges the plan with representative dialogue and emotion changes and independently checks the actual audition. A lead integrates both approved inputs, validates structural completeness, and freezes the render plan. A script can detect missing IDs, overlapping spans, source mismatch or unreviewed candidates; it cannot itself establish literary meaning or emotional quality.

## Output policy

Do not publish manuscript or generated audio unless the user authorizes the destination. Work on a separate revision when restarting an audiobook, retain prior renders and existing user previews. Model downloads, voices, authentication and hardware access remain a separate user-approved local workflow. Native audio proof requires actual synthesis and listening, not a simulated read. If only the sidecar is available, deliver it with the exact pending synthesis/QA step.

## Existing render plans and the optional local renderer

If a prior production already has an exact normalized speech plan, use `scripts/legacy_plan_adapter.py` to align it against the original source and verified source manifest rather than discarding stable IDs. The adapter requires exact source agreement and refuses fuzzy matching, stale offsets, ambiguous ranges, and unmapped replacements. Generated structural words/spacing are kept distinct from literal raw manuscript spans. Use the matching compiler with approved direction and occurrence review for a legacy restart; see CLI help and synthetic tests for required fields. Never include project-specific manuscript or plans in a plugin ZIP or the skill repo.

The optional `scripts/kokoro_render.py` supports an installed local Kokoro ONNX environment. It verifies render-ready sidecar status, canonical source and queue fingerprints, every exact provenance/cache key, and actual ONNX model and voice-pack SHA-256 hashes. Its renderer settings must explicitly declare language, model and voice pack hashes, sentence/clause pauses, and a pace-to-speed map or exact per-beat speed (or an equivalent approved control). `voice_id` must select an actual voice. The adapter deliberately does not interpret emotional annotations as instructions to Kokoro.

```sh
python scripts/kokoro_render.py --sidecar reviewed/narration-sidecar.json --source manuscript.md --model /path/model.onnx --voices /path/voices.bin --out rendition-v1 --audition UNIT_ID_A,UNIT_ID_B
```

Auditions use a separate directory and are explicitly not full-book completion. Once reviewed and authorized, omit `--audition` and add `--encode-m4a` for chapter WAV assembly and a technically verified chapter-marked M4A. The optional renderer requires `kokoro_onnx`, `onnxruntime`, `numpy`, `soundfile`, and, for M4A, PyAV; it uses actual installed local weights, never fetches them, forces CPU, supports optional `--idle` on Windows, and locks the output to block duplicate workers. Cache keys incorporate compiled provenance and exact mapped controls/model hashes. `--resume-stale-lock` only works when the prior exact process is confirmed absent through psutil. Technical M4A verification is not listening approval. Always inspect auditions; any further expressive engine needs a separate adapter, voice continuity demonstration and approval before production.

See `python -m unittest discover -s tests -v` for synthetic regression checks (no models required). A real short Kokoro run on an authorized installed model is an additional integration test, not a dependency of the portable preprocessor.

### Exact restart of an existing audiobook plan

For a prior normalized chapter/segment plan with original source and source manifest, run `scripts/legacy_plan_adapter.py SOURCE --render-plan PLAN --manifest MANIFEST --out DIR` to verify every prior spoken unit and map normalized occurrence offsets back to exact raw spans. `scripts/compile_legacy_queue.py SOURCE --render-plan PLAN --manifest MANIFEST --director-score SCORE --occurrences OCCURRENCES --out DIR` creates the draft legacy sidecar and a review template. The `--review REVIEW` file explicitly binds exact source, normalized plan, director score, occurrence approvals, authorized renderer, scope and independent reviewer; it cannot imply approval from a draft. Select scope `audition` and list exact unit IDs first. Adapt review for full scope only after the approved controls and audition; recompile and verify with `--verify-sidecar` when needed. See the legacy adapter/compiler `--help` and the synthetic tests for schema details.

The aligned legacy projection preserves intentional normalized speech, generated chapter prefix and explicit structural pauses; it distinguishes synthetic characters in its offset map and rejects ambiguous substitutions. The compiler records source/plan/score/occurrence/review hashes and uses exact approved spoken-hint substitutions, per-unit beat pauses, the original source structural breaks and actual renderer settings. Set `scene_break_pause_ms` to zero for this legacy queue because source pauses are already carried into the next unit.

The actual Kokoro adapter explicitly rejects full render from an audition-only review. Each user project keeps its private reviewed files, manuscript and audio outside the plugin/repository.

Dry audio caches are deliberately separate from complete reviewed-plan provenance. A newly reviewed pronunciation or assembly-only pause does not invalidate every unchanged waveform. Use --reuse-cache with the previous version's read-only segments directory; the adapter reuses only an identical actual phoneme sequence, model and voice pack SHA, voice, speed and speech pause controls, with verified WAV hash and shape. New spoken pronunciations or changed acoustic controls require new audio. Source/queue review and per-row provenance are still validated separately. A synthetic two-unit actual Kokoro run confirmed both waveforms reused (zero new synthesis) when only the review and assembly pause changed.
