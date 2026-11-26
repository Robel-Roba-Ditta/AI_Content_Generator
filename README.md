# The Heritage Short — Borrowed Light

A reproducible, storyboard-driven AI short-film pipeline that turns one JSON contract ([storyboard.json](storyboard.json)) into keyframes, moving clips, an original instrumental score, speech narration, burned-in subtitles, and finished 9:16 and 16:9 MP4 exports.

## Quickstart

### Prerequisites
- Python 3.11 or 3.12 via [uv](https://docs.astral.sh/uv/)
- [FFmpeg](https://ffmpeg.org/download.html) 4.4+ and `ffprobe` on `PATH`
- `make` (optional — every command also runs directly via `uv run python -m pipeline ...` on Windows, macOS, and Linux)

### 1. Clone and install
```bash
git clone <your-repo-url>
cd heritage-short
uv sync
```
*(Or `make setup` on Linux/macOS/WSL.)*

### 2. Configure credentials
Copy `.env.example` to `.env` and fill in your own free-tier credentials (`.env` is gitignored):

```bash
cp .env.example .env
```

| Variable | Where to get it | Used for |
| --- | --- | --- |
| `GEMINI_API_KEY` | [Google AI Studio](https://aistudio.google.com/apikey) | Storyboard drafting and Gemini TTS narration |
| `CF_ACCOUNT_ID`, `CF_API_TOKEN` | Cloudflare dashboard ("Workers AI" token) | Reference sheet and keyframe images (`flux-2-klein-4b`) |
| `KAGGLE_USERNAME`, `KAGGLE_API_TOKEN` | Kaggle Settings -> API (phone-verified account) | Wan 2.2 video clips and ACE-Step 1.5 score on Kaggle T4 GPUs |

Verify provider connectivity and log initial latencies:
```bash
uv run python -m pipeline smoke
```

### 3. Run the pipeline
```bash
uv run python -m pipeline film
```
*(Or `make film` if you have `make` installed.)*

Outputs are written to `outputs/final/heritage_9x16.mp4` and `outputs/final/heritage_16x9.mp4`, with quality metrics in `outputs/final/qc.json`.

## Pipeline stages

```
storyboard.json  (validated against schema/storyboard.schema.json before every run)
   |
   +--> narration   Gemini TTS        -> outputs/narration/sNN.wav + outputs/timeline.json
   +--> keyframes   FLUX.2 klein      -> outputs/refs/<char>.png + outputs/keyframes/sNN.png
   +--> shots       Wan 2.2 (Kaggle)  -> outputs/shots/sNN.mp4 (falls back to FFmpeg zoompan)
   +--> music       ACE-Step (Kaggle) -> outputs/music/cand_<seed>.wav
   |
   v
assemble (FFmpeg) -> 9:16 + 16:9 MP4s, ducked score, -14 LUFS loudness, subtitles, AI end card
   |
   v
qc (FFprobe/FFmpeg) -> outputs/final/qc.json
```

See [ARCHITECTURE.md](ARCHITECTURE.md) for contract details, content-addressed caching, and failure handling.

## Regenerating a single shot

Every output is cached by a SHA-256 hash of its inputs and parameters (`outputs/manifest.json` + `.cache/store/`). Changing one shot's narration or keyframe prompt only regenerates that shot:

```bash
uv run python -m pipeline status
# edit one prompt or narration line in storyboard.json
uv run python -m pipeline status
uv run python -m pipeline film --skip shots
```

Force-regenerate a single item explicitly:
```bash
uv run python -m pipeline film --force keyframes:s04
```

## Commands

| Direct command (`uv run ...`) | Makefile equivalent | Purpose |
| --- | --- | --- |
| `uv run python -m pipeline film` | `make film` | Run all stages and export both MP4s |
| `uv run python -m pipeline status` | `make status` | Show fresh/stale/missing outputs and daily usage |
| `uv run python -m pipeline radio` | `make radio` | Render audio-only radio cut (`outputs/radio/`) |
| `uv run python -m pipeline smoke` | `make smoke` | Run one call per provider and log latency |
| `uv run pytest && uv run python -m pipeline validate && uv run python -m pipeline secrets` | `make check` | Run unit tests, schema validation, and secret scan |
| `uv run python -m pipeline costs` | `make costs` | Rebuild measured cost tables in `COSTS.md` |
| `uv run python -m pipeline draft` | `make draft` | Draft `storyboard.draft.json` from `story/brief.md` |
| `uv run python -m pipeline calibrate` | `make calibrate` | Run Wan 2.2 calibration matrix on Kaggle |

Options for `film`: `--only <stages>`, `--skip <stages>`, `--force <stage:item>`, and `EXPERIMENT=E4` environment variable to tag calls in `runs.jsonl`.

## Project layout

```
storyboard.json            Single contract across all stages
schema/                    JSON Schema for storyboard validation
pipeline/                  Stage scripts, providers, remote Kaggle runners, shared cache/retry/log
story/brief.md             Story brief used as creative source
examples/                  Starter storyboard template for creating your own film
assets/fonts/              Bundled Noto Sans & Noto Sans Ethiopic fonts (SIL OFL)
tests/                     Offline unit test suite
DESIGN.md                  Audience, intent, shot reasons, and user tests
ARCHITECTURE.md            Technical design, caching, and FFmpeg assembly details
EXPERIMENTS.md             Controlled experiment hypotheses and results
FAILURES.md                Troubleshooting log
COSTS.md                   Measured latency, free-tier limits, and list-price equivalents
ETHICS.md                  Consent record, model licences, data terms, and AI labelling
```

## Contributing

Contributions are welcome! Please read [CONTRIBUTING.md](CONTRIBUTING.md) before opening a pull request.

## Licence

Code in this repository is licensed under the [MIT License](LICENSE). Bundled fonts in [assets/fonts](assets/fonts/README.md) are licensed under the SIL Open Font License 1.1.
