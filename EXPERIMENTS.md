# Experiments

Each entry records a hypothesis, one controlled change, and the observed result. Model calls belonging to an experiment are tagged in `runs.jsonl` using `EXPERIMENT=E<n>` and saved cleanly without guessing results.

| Id | Question | Status |
| --- | --- | --- |
| E1 | Narration as one take, or one call per line? | not run yet |
| E2 | Does a style instruction change the voice pacing? | not run yet |
| E3 | Which Gemini preset male voice fits *Borrowed Light* best? | not run yet |
| E4 | Does the three-age reference sheet keep the mustard-jacket identity consistent? | not run yet |
| E5 | Fixed style block vs. paraphrased style descriptions? | not run yet |
| E6 | Keyframe size: 1024 vs. 1440 pixels for 9:16 cropping? | not run yet |
| E7 | Wan 2.2 TI2V-5B speed and VRAM on Kaggle 2x T4? | not run yet |
| E8 | Motion-only video prompts vs. re-describing the character? | not run yet |
| E9 | Three ACE-Step 1.5 score candidates (A, B, C): which fits best under narration? | not run yet |
| E10 | Ducking settings: attack 200 ms / release 1200 ms vs. slower 300 ms / 1500 ms? | not run yet |
| E11 | Loudness normalisation: one-pass vs. two-pass `loudnorm`? | not run yet |
| E12 | Pan-and-zoom (`zoompan`): native crop vs. 3x prescale? | not run yet |

---

## E1. Narration as one take, or one call per line?
- **Hypothesis:** One call per shot makes single-line retakes cheap and yields exact per-shot durations, while a single full take (`radio`) may sound slightly more continuous.
- **Change:** Generate the 10 lines once via `radio` (one call) and once via `narration` (10 calls) with identical voice and style instruction.
- **Result:** not run yet.

## E2. Does a style instruction change the voice pacing?
- **Hypothesis:** Adding `warm, calm, reflective male voice, slow unhurried pace` will slow delivery (measurable as longer duration) compared with an empty style instruction.
- **Change:** Synthesise Shot 01 with and without `style_instruction`, holding model and voice fixed.
- **Result:** not run yet.

## E3. Which Gemini preset male voice fits *Borrowed Light* best?
- **Hypothesis:** Deep/calm male presets (`Charon`, `Orus`, `Umbriel`) will differ in warmth and pause clarity on numeric lines like Shot 06 (`92%` / `18%`).
- **Change:** Compare preset voices on the same line, keeping text and style fixed.
- **Result:** not run yet.

## E4. Does the three-age reference sheet keep the mustard-jacket identity consistent?
- **Hypothesis:** Conditioning keyframes on the three-age reference sheet keeps facial features, curly hair, and the mustard-yellow jacket consistent across child, teen, and adult shots; text-only prompts drift.
- **Change:** Compare Shots 02, 06, and 09 generated with and without the reference sheet at fixed seeds.
- **Result:** not run yet.

## E5. Fixed style block vs. paraphrased style descriptions?
- **Hypothesis:** Prepending/appending the exact `style_block` verbatim preserves uniform ochre/terracotta/teal palette and brush texture better than paraphrasing per shot.
- **Change:** Generate 3 shots with identical `style_block` vs. paraphrased wording at fixed seeds.
- **Result:** not run yet.

## E6. Keyframe size: 1024 vs. 1440 pixels for 9:16 cropping?
- **Hypothesis:** A 9:16 crop of 1024x1024 is 576 px wide (1.875x upscale to 1080), whereas 1440x1440 yields 810 px wide (1.33x upscale) at higher neuron cost.
- **Change:** Generate one keyframe at 1024 and 1440 with the same seed and compare 9:16 crop sharpness and neuron cost.
- **Result:** not run yet.

## E7. Wan 2.2 TI2V-5B speed and VRAM on Kaggle 2x T4?
- **Hypothesis:** Offloaded fp16 inference fits inside 16 GB VRAM per T4 at 704x704x49 frames and completes within 5–15 minutes per clip.
- **Change:** Run `calibrate` matrix across resolutions, frame counts, and steps on Kaggle 2x T4.
- **Result:** not run yet.

## E8. Motion-only video prompts vs. re-describing the character?
- **Hypothesis:** Keeping `motion.prompt` focused purely on camera and movement preserves the keyframe's character and palette better than repeating full subject descriptions.
- **Change:** Run Shot 02 with motion-only prompt vs. full character+scene prompt at fixed seed.
- **Result:** not run yet.

## E9. Three ACE-Step 1.5 score candidates (A, B, C): which fits best under narration?
- **Hypothesis:** Prompt A (krar + felt piano, Ethiopian pentatonic feel) will complement the hillside and family story better than B (ambient electronic) or C (orchestral strings/percussion) without masking the male voice.
- **Change:** Generate all three candidates from `storyboard.json` (`candidate_captions` A, B, C with seeds 7, 21, 42):
  - **A (seed 7):** `"instrumental, soft plucked krar and felt piano, Ethiopian pentatonic feel, gentle strings swelling to a hopeful ending, 72 BPM, warm, intimate"`
  - **B (seed 21):** `"instrumental, ambient electronic pads with a light pulse and pentatonic melody, slowly building, hopeful and modern, 72 BPM"`
  - **C (seed 42):** `"instrumental, cinematic strings and light hand percussion, reflective opening that builds to an uplifting resolution, 72 BPM"`
- **Measure:** Audition all three ducked under the narration on both phone speaker and headphones, then record `music.chosen` and `music.choice_reason` in `storyboard.json`.
- **Result:** not run yet.

## E10. Ducking settings: attack 200 ms / release 1200 ms vs. 300 ms / 1500 ms?
- **Hypothesis:** A slightly faster attack (200 ms vs. 300 ms) prevents opening syllables from being masked by the score while remaining smooth.
- **Change:** Compare `mix.duck` at `200/1200` vs. `300/1500` on the same audio mix.
- **Result:** not run yet.

## E11. Loudness normalisation: one-pass vs. two-pass `loudnorm`?
- **Hypothesis:** Two-pass linear `loudnorm` hits `-14` LUFS more accurately without dynamic gain pumping.
- **Change:** Compare one-pass vs. two-pass `loudnorm` on the assembled soundtrack and measure via `ebur128`.
- **Result:** not run yet.

## E12. Pan-and-zoom (`zoompan`): native crop vs. 3x prescale?
- **Hypothesis:** Enlarging the cropped still 3x before FFmpeg `zoompan` prevents whole-pixel step jitter on slow Ken Burns pans.
- **Change:** Render a slow pan-and-zoom with `PRESCALE=1` vs. `PRESCALE=3` and inspect motion smoothness.
- **Result:** not run yet.
