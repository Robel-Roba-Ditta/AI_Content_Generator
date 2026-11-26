# The Heritage Short — Borrowed Light

A reproducible, storyboard-driven AI short-film pipeline that compiles a single declarative JSON contract (`storyboard.json`) into narration, character-consistent keyframes, optional video clips, score candidates, burned-in subtitles, and final 9:16 and 16:9 MP4 exports.

**About the film (*Borrowed Light*):** A 10-shot (80.5 s) short film written for Ethiopian high-school and first-year university students, young self-taught developers, and family. A boy who never owned a computer learns by opening and repairing neighbours' machines, passes two competitive gates into software engineering, and grows into an AI engineer who keeps his door open for the next child.

---

## Pipeline Diagram

```mermaid
flowchart LR
    S[storyboard.json] --> V[validate.py]
    V --> N[narration.py<br/>Gemini TTS]
    V --> K[keyframes.py<br/>FLUX.2 klein 4B]
    V --> M[music.py<br/>ACE-Step 1.5 on Kaggle]
    K --> SH[shots.py<br/>Wan 2.2 on Kaggle]
    N -->|timeline.json| A[assemble.py<br/>FFmpeg]
    K -->|stills / Ken Burns fallback| A
    SH -->|clips| A
    M -->|chosen score / pad fallback| A
    A --> O[9:16 & 16:9 MP4s + SRT/ASS]
    O --> QC[qc.py -> qc.json]
```

---

## Requirements

All stages are designed for **free-tier APIs and open-weight models**:

- **Python 3.11 or 3.12** managed via [uv](https://docs.astral.sh/uv/) (`.python-version` targets `3.12`)
- **FFmpeg 4.4+ and `ffprobe`** available on `PATH` (or installed via `winget install Gyan.FFmpeg` on Windows)
- **GNU `make`** *(optional — every command also runs directly via `uv run python -m pipeline ...` on Windows, macOS, and Linux)*
- **Free-tier provider accounts** *(only needed when generating new narration/images/clips/music rather than re-assembling existing outputs)*:
  - **Gemini API key** ([Google AI Studio](https://aistudio.google.com/apikey)) — storyboard drafting (`gemini-3.8-flash`) & speech narration (`gemini-3.8-flash-tts`)
  - **Cloudflare Workers AI** Account ID + Workers AI API token — reference sheet & keyframes (`@cf/black-forest-labs/flux-2-klein-4b`)
  - **Kaggle** username + API token (phone-verified account) — remote 2x T4 GPU batch jobs for Wan 2.2 TI2V-5B (`shots`) and ACE-Step 1.5 (`music`); Google Colab can also be used manually as an alternative

---

## Quick Start

1. **Clone and enter the repository**
   ```bash
   git clone https://github.com/Robel-Roba-Ditta/AI_Content_Generator.git
   cd AI_Content_Generator
   ```

2. **Create `.venv` and install pinned dependencies**
   ```bash
   uv sync
   ```
   *(Or `make setup` on Linux/macOS/WSL.)*

3. **Configure credentials**
   Copy `.env.example` to `.env` (`.env` is gitignored) and add your own keys:
   ```bash
   cp .env.example .env
   ```
   Run the smoke test to verify provider connectivity (logs one call per provider to `runs.jsonl`):
   ```bash
   uv run python -m pipeline smoke
   ```
   *(Or `make smoke`.)*

4. **Run the full pipeline with one command**
   ```bash
   make film
   ```
   Or cross-platform without `make`:
   ```bash
   uv run python -m pipeline film
   ```
   This validates `storyboard.json`, runs `narration -> keyframes -> shots -> music -> assemble -> qc`, and writes `outputs/final/heritage_9x16.mp4`, `outputs/final/heritage_16x9.mp4`, and `outputs/final/qc.json`.

   > **Note on reproducing without API keys:** Reference sheet, keyframe PNGs, and narration WAVs are committed in `outputs/` with their content hashes in `outputs/manifest.json`. Running `uv run python -m pipeline film --skip shots,music` (or `make film SKIP=shots,music`) reuses those cached files with zero model calls and re-assembles both MP4s locally via FFmpeg.

### All Available Commands

| Command (`uv run ...`) | Makefile equivalent | Description |
| --- | --- | --- |
| `uv run python -m pipeline film` | `make film` | Run the full end-to-end pipeline |
| `uv run python -m pipeline status` | `make status` | Show fresh/stale/missing outputs and daily usage |
| `uv run python -m pipeline radio` | `make radio` | Build audio-only radio cut (`outputs/radio/`) |
| `uv run python -m pipeline smoke` | `make smoke` | Call each provider once and log latency |
| `uv run pytest && uv run python -m pipeline validate && uv run python -m pipeline secrets` | `make check` | Run unit tests, schema validation, and secret scan |
| `uv run python -m pipeline costs` | `make costs` | Rebuild measured tables in `COSTS.md` from `runs.jsonl` |
| `uv run python -m pipeline draft` | `make draft` | Draft `storyboard.draft.json` from `story/brief.md` |
| `uv run python -m pipeline calibrate` | `make calibrate` | Run Wan 2.2 benchmark matrix on Kaggle |

---

## How to Regenerate a Single Shot

Every stage computes a deterministic SHA-256 cache key over its inputs, parameters, and upstream file hashes. Changing one shot only invalidates that shot:

```bash
# 1. Check current cache state
uv run python -m pipeline status

# 2. Edit one keyframe prompt or narration line in storyboard.json (for example shot s04)

# 3. Confirm only s04 is marked STALE
uv run python -m pipeline status

# 4. Rerun the pipeline (skipping remote Kaggle GPU stages if testing locally)
uv run python -m pipeline film --skip shots,music
```

In `runs.jsonl`, the `stage_summary` for `keyframes` will record `reused: 10, generated: 1` (`s04`), and only one new `model_call` entry is written. Reverting `storyboard.json` restores the previous output from `.cache/store/` without making another API call.

You can also force a single item explicitly:
```bash
uv run python -m pipeline film --force keyframes:s04
```

---

## Repository Structure

```text
.
├── .env.example               Template of required environment variables (empty values)
├── .gitattributes             Enforces binary media handling and LF endings for deterministic hashes
├── .gitignore                 Excludes .env, .venv/, .cache/, __pycache__/, and large final MP4s
├── .python-version            Pins Python 3.12 for uv
├── ARCHITECTURE.md            Technical design of stages, contracts, caching, retries, and FFmpeg assembly
├── CONTRIBUTING.md            Contribution workflow and pre-PR verification commands
├── COSTS.md                   Measured latencies/tokens/neurons, free-tier limits, and list-price equivalents
├── DESIGN.md                  Audience, intent, shot reasons, and audience test templates
├── ETHICS.md                  Author consent record, model licences, data terms, and AI labelling plan
├── EXPERIMENTS.md             Controlled experiment hypotheses and results log
├── FAILURES.md                Real troubleshooting blockers encountered, fixes, and workarounds
├── LICENSE                    MIT License
├── Makefile                   Single-command targets (`make film`, `make check`, `make status`, etc.)
├── README.md                  Project overview, setup, commands, and limitations
├── pyproject.toml             Pinned Python dependencies, pytest config, and ruff lint rules
├── runs.jsonl                 Append-only structured log of every model call attempt and stage summary
├── storyboard.json            Single contract between all stages (film, style, characters, 10 shots, mix)
├── uv.lock                    Exact locked dependency graph
├── assets/fonts/              Bundled Noto Sans & Noto Sans Ethiopic fonts + OFL license notice
├── examples/                  Starter `storyboard.example.json` template
├── outputs/                   Generated evidence artifacts (refs, keyframes, narration, subtitles, qc.json)
├── pipeline/                  Stage scripts (`script`, `narration`, `keyframes`, `shots`, `music`, `assemble`, `qc`)
│   ├── common/                Shared config, content-addressed cache, FFmpeg wrapper, retries, runlog
│   ├── providers/             Gemini API, Cloudflare Workers AI, and Kaggle CLI wrappers
│   └── remote/                Standalone batch scripts pushed to Kaggle (`wan_job.py`, `music_job.py`)
├── schema/                    JSON Schema (`storyboard.schema.json`) validated before every run
├── story/                     Creative brief (`brief.md`)
└── tests/                     Offline pytest suite (schema, caching, retries, timeline, subtitles, geometry)
```

---

## How Caching, Retries, and Logging Work

- **Caching (`pipeline/common/cache.py`):** Outputs are keyed by `SHA-256(stage, version, spec, input_file_sha256s)` using canonical Unicode-NFC JSON, tracked in `outputs/manifest.json`, and backed up in `.cache/store/`. Assembly caches individual video segments in `.cache/segments/` and mixed audio in `.cache/audio/`.
- **Retries & Quotas (`pipeline/common/retry.py`):** Transient errors (HTTP 429 per-minute limits, 5xx, timeouts, SSL EOFs) retry with exponential backoff + jitter. Daily quota exhaustion raises `QuotaExhausted` immediately without wasting retries.
- **Logging (`pipeline/common/runlog.py`):** Every provider attempt runs inside a `runlog.model_call` context manager whose `finally` block appends a JSON line to `runs.jsonl` with model, parameters, seed, latency, status, error, and cost in provider units. See [ARCHITECTURE.md](ARCHITECTURE.md) for full details.

---

## Cost and Quota Notes

No paid billing was used (`$0` spent). All measured figures and observed free-tier limits are documented in [COSTS.md](COSTS.md):

- **Measured in [COSTS.md](COSTS.md)** *(from 41 log lines / 32 model call attempts)*:
  - Gemini (`smoke` + `narration`): 13 calls (1 transient SSL failure retried), 184 input / 1,691 output tokens (~`$0.0151` list-price equivalent).
  - Cloudflare Workers AI (`refs` + `keyframes`): 19 calls (2 safety-filter rejections retried), ~1,857 estimated neurons (~`$0.0204` list-price equivalent).
- **Observed free-tier limits recorded in [COSTS.md](COSTS.md):**
  - Gemini TTS (`gemini-3.8-flash-tts`, `gemini-3.8-flash-lite-tts`): 3 RPM, 10 requests/day per model (resets 11:00 EAT / midnight PT).
  - Gemini text (`gemini-3.8-flash` / `gemini-3.5-flash-lite`): 20 RPD / 500 RPD respectively.
  - Cloudflare Workers AI: 10,000 neurons/day (resets 00:00 UTC / 03:00 EAT).

---

## Documentation Index

- [DESIGN.md](DESIGN.md) — Audience, intent, shot justifications, and user-testing records
- [ARCHITECTURE.md](ARCHITECTURE.md) — Stage contracts, caching, retries, Kaggle orchestration, and FFmpeg assembly
- [EXPERIMENTS.md](EXPERIMENTS.md) — Controlled hypotheses and experiment log
- [FAILURES.md](FAILURES.md) — Real failures encountered during setup and generation, and how each was fixed
- [COSTS.md](COSTS.md) — Measured latencies, tokens/neurons, free-tier quotas, and list-price equivalents
- [ETHICS.md](ETHICS.md) — Author consent record, third-party privacy, licences, and AI labelling plan

---

## Ethics and Labelling

- **Consent:** Recorded in [ETHICS.md](ETHICS.md) — the story is the author's own (`Robel`), third parties appear only as anonymous silhouettes, Shot 10's child is fictional, and narration uses a stock Gemini TTS preset voice (`Charon`, no voice cloning).
- **AI Labelling:** A visible 4-second `"Made with AI"` end card is rendered in both cuts, container metadata embeds the disclosure string, SynthID/provenance metadata is left untouched, and platform AI-disclosure switches are enabled on publication.
- **Model & Asset Licences:** FLUX.2 klein 4B (Apache 2.0), Wan 2.2 TI2V-5B (Apache 2.0), ACE-Step 1.5 (MIT), Gemini API (Google API Terms), Noto fonts (SIL OFL 1.1).

---

## Known Limitations

- **Kaggle GPU & Music pending phone verification:** Kaggle batch job `robelroba/heritage-music-1126-2201` exited in preflight without GPU or outbound internet (`FAILURES.md` F3). Until Kaggle phone verification is completed, `shots` and `music` have not generated Wan 2.2 clips or ACE-Step candidates, so `outputs/final/heritage_*.mp4` currently use FFmpeg Ken Burns pan-and-zoom on all 10 keyframes and the deterministic placeholder audio pad (`qc.json` flags `score_is_generated_music: placeholder` and `score_was_chosen: null`).
- **Pending manual tests & experiments:** `DESIGN.md` User Test 1 (radio cut) and Test 2 (near-final cut), `EXPERIMENTS.md` (`E1`–`E12`), and the final-cut sign-off row in `ETHICS.md` are still pending completion.
- **Large MP4 exports excluded from Git:** Rendered `outputs/final/*.mp4` files (~30–31 MB each) are gitignored in `.gitignore` and rebuilt deterministically by `make film` / `uv run python -m pipeline film`.
- **Windows `make`:** Windows environments without GNU `make` should run `uv run python -m pipeline <command>` directly.

---

## Licence

The pipeline source code is licensed under the [MIT License](LICENSE). Bundled fonts in `assets/fonts/` are licensed under the SIL Open Font License 1.1 ([NOTO-COPYRIGHT-AND-OFL.txt](assets/fonts/NOTO-COPYRIGHT-AND-OFL.txt)).
