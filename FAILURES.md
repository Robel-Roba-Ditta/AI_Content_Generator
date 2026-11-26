# Failures

A journal of real blockers encountered while setting up and running the pipeline, what was tried, and how each was resolved or worked around.

## F1. FFmpeg not found on Windows PATH right after installation
- **What broke:** `assemble` raised `FileNotFoundError: [WinError 2]` because `ffmpeg` and `ffprobe` were missing on Windows `PATH`, and after `winget install Gyan.FFmpeg` completed, existing shell sessions had not refreshed `PATH`.
- **Fix:** Updated `_exe()` in [pipeline/common/ffmpeg.py](pipeline/common/ffmpeg.py) to fall back to Windows WinGet installation/link paths when `shutil.which("ffmpeg")` is `None`. Both 9:16 and 16:9 exports built cleanly (`80.46 s`, `-14.6 LUFS`, `-2.0 dBTP`).

## F2. Transient SSL EOF error during Gemini TTS narration (`s06`)
- **What broke:** Shot `s06` failed on attempt 1 with `Retryable: Gemini speech error None: [SSL: UNEXPECTED_EOF_WHILE_READING]` after 25.1 s (`runs.jsonl` line 11).
- **Resolution:** `with_retries` classified the transport error as `Retryable`, backed off for 1.2 s, and succeeded on attempt 2 (`runs.jsonl` line 12, 7.87 s of audio).

## F3. Kaggle batch session launched without GPU or internet (`robelroba`)
- **What broke:** The ACE-Step 1.5 music job (`robelroba/heritage-music-1126-2201`) ended in 32.1 s with `preflight_ok: false`, `"no internet in this session"`, and `"no GPU in this session (nvidia-smi missing)"` (`runs.jsonl` line 9).
- **Cause:** Kaggle disables GPU accelerators and outbound internet in batch kernels until the account completes phone verification (or if weekly GPU quota is exhausted).
- **Workaround / Next step:** Assembly fell back cleanly to the generated D-minor placeholder pad (`outputs/final/heritage_9x16.mp4` and `heritage_16x9.mp4`), and `qc.json` flags `score_is_generated_music: placeholder`. Needs phone verification on the Kaggle account before re-running `music` and `shots`.

## F4. Cloudflare safety filter rejected two harmless prompts (`s02`, `s10`)
- **What broke:** During the initial keyframe run, `s02` and `s10` returned `400 AiError: Your output has been flagged. Please choose another prompt / input image combination` on attempt 1 (`runs.jsonl` lines 21 and 31).
- **Resolution:** `keyframes._generate()` automatically retried with `seed + 1000` and both succeeded cleanly on attempt 2 (`runs.jsonl` lines 22 and 32).

## F5. Three-figure reference sheet leaked duplicate figures and logos into initial keyframes
- **What broke:** Conditioning on the three-age reference sheet (`outputs/refs/protagonist.png`) caused FLUX.2 klein 4B to reproduce multiple copies of the mustard-jacket character in `s06` (three figures in a row), add an extra arm / duplicate jacket colour in `s02` and `s03`, light all desks in `s05`, and draw a brand logo on the laptop in `s10`.
- **Fix:** Refined the keyframe prompts and seeds in `storyboard.json` for `s02`, `s03`, `s04`, `s05`, `s06`, and `s10` (explicitly describing dark clothes for silhouettes, unlit desks in shadow, and an unbranded smooth laptop lid), then ran `keyframes` incrementally (`reused 5, generated 6` in `runs.jsonl`).
