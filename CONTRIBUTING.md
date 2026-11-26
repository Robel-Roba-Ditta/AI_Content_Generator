# Contributing

Thank you for contributing!

## Setup

1. Install [uv](https://docs.astral.sh/uv/) and [FFmpeg](https://ffmpeg.org/download.html) (4.4+ with `ffprobe`).
2. Install Python dependencies:
   ```bash
   uv sync
   ```
3. Copy `.env.example` to `.env` if you plan to test live model providers. Never commit `.env` or any credentials.

## Checks Before Submitting a PR

Run the full check suite locally (works on Linux, macOS, and Windows without needing API keys):

```bash
uv run pytest
uv run python -m pipeline validate
uv run python -m pipeline secrets
```

(Or `make check` on Unix-like systems.)

## Guidelines

- Keep `storyboard.json` as the single source of truth for prompts, seeds, model names, and mix settings; validate any schema changes with `tests/test_validate.py`.
- Keep all file paths relative to `config.ROOT` so the pipeline stays cross-platform.
- Ensure every external model call goes through `pipeline.common.runlog.model_call` (or remote job logging) and respects `Retryable` vs `QuotaExhausted`.
- Do not commit generated media blobs from test runs, `.env`, `.cache/`, or personal machine paths.
