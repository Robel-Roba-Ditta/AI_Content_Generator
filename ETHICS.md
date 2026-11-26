# Ethics: consent, licences and labelling

## 1. Consent

### Subject consent and third-party privacy
- **Subject consent:** The story of *Borrowed Light* is the author's own life story, and the author (Robel) consents to telling it and to generating a stylised 2D hand-painted depiction of himself across three ages.
- **No real third parties depicted:** Neighbours, classmates, teammates, and colleagues appear only as anonymous, faceless silhouettes (`storyboard.json` and `story/brief.md`). The child in Shot 10 is fictional. No real person's photograph, likeness, or name (other than the author's own) is sent to any image or video model.
- **No cloned voice:** Narration uses a stock prebuilt Gemini TTS male preset voice, not a recording or clone of any real person's voice.

### Consent record

| Item | Record |
| --- | --- |
| Whose story the film tells | Robel (the film's author; own story) |
| Relationship to the author | Self |
| Who gave consent | Robel (self-consent recorded prior to generation) |
| Date and how it was given | 2026-11-26, written in the film brief and committed here before generation |
| What they agreed to | Public release of the story, English narration text, and stylised hand-painted character depiction |
| Real third parties | None identifiable; neighbours, classmates, and colleagues are faceless silhouettes; Shot 10 child is fictional |
| Near-final film review before release | *Pending final cut review by author* |

## 2. Private data and where it goes

| Sent to | What is sent | Provider data terms |
| --- | --- | --- |
| Gemini API (free tier) | Narration lines and (optionally) storyboard draft prompts | Google's pricing page notes free-tier content may be used to improve products; sensitive personal addresses and full names of third parties are excluded. |
| Cloudflare Workers AI | Image prompts and the character reference sheet | Cloudflare's Workers AI data-usage documentation states customers retain ownership and inputs are not used to train models. |
| Kaggle | Keyframe images, motion prompts, and music captions inside private batch notebooks | Stored in the author's private Kaggle kernel workspace (`KAGGLE_USERNAME`). |

## 3. Licences

| Component | Used for | Licence | What it means for this film |
| --- | --- | --- | --- |
| FLUX.2 klein 4B (Black Forest Labs) | Reference sheet and keyframes | Apache 2.0 | Outputs usable freely, including commercially (9B non-commercial variant is not used). |
| Wan 2.2 TI2V-5B (Alibaba) | Moving shots | Apache 2.0 | Outputs usable freely. |
| ACE-Step 1.5 | Original instrumental score | MIT | Trained on licensed, royalty-free, and synthetic data; outputs usable commercially. |
| Gemini API (Flash & Flash TTS) | Storyboard drafting & narration | Gemini API Terms of Service | Used under Google API terms; TTS audio carries SynthID watermark. |
| FFmpeg | Audio/video assembly & loudness | LGPL/GPL | External CLI tool; not bundled in this repository. |
| Noto Sans & Noto Sans Ethiopic | Subtitles and end card | SIL Open Font License 1.1 | Bundled in `assets/fonts/` with `NOTO-COPYRIGHT-AND-OFL.txt`. |
| Repository code | Pipeline scripts | MIT | See [LICENSE](LICENSE). |

## 4. Labelling

1. **On screen:** 4-second end card beginning with *"Made with AI"* and listing the models used (enforced by `pipeline/validate.py`).
2. **In file metadata:** The MP4 container `comment` tag carries the AI disclosure string.
3. **On platform:** Published with the platform's AI-generated content label enabled.
4. **Watermarks & provenance:** Nothing strips SynthID or C2PA provenance metadata; FFmpeg only mixes, normalises loudness, and burns in subtitles. (Open-weight models used here do not attach C2PA metadata, and whether SynthID survives AAC compression has not been independently verified.)

## 5. Style

All image prompts describe visual qualities (`Hand-painted 2D animation style, soft brush texture, warm film grain, golden and amber light against deep teal shadows...`) without naming any living artist or copying real brand logos.
