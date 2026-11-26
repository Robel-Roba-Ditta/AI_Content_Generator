# Design

Who **"Borrowed Light"** is for, what it should leave them with, and what two rounds of audience testing changed.

## 1. Audience and intent

*Written before generation.*

- **Who will watch:** Ethiopian high-school and first-year university students, young self-taught developers who lack resources, and my family.
- **Where they will watch:** Phone feeds (TikTok, YouTube Shorts, Telegram, Instagram), so the vertical 9:16 export is the primary cut (with sound on).
- **The story in one sentence (logline):** A boy who never owned a computer learns how they work at his neighbours' houses, passes two gates most classmates never pass, and grows into an engineer who builds AI and keeps the door open for the next child.
- **What they should feel or understand when it ends:** *"Not owning a computer does not decide who I can become."* They should leave feeling encouraged and convinced that success should be shared.
- **The need, as a "how might we" sentence:** How might we show students without hardware or privilege that curiosity and persistence still open the door—and remind engineers who made it to keep that door open?
- **Central motif:** **Borrowed Light** — the cool glow of someone else's screen on the boy's face in the first half; in the final shot, his own screen lights the face of a curious child.

## 2. Ideas considered

| Approach | What it would look like | Why it was or was not chosen |
| --- | --- | --- |
| Direct talking-head documentary | Author speaking to camera with screen recordings and photos | Harder to protect privacy of neighbours/classmates and lacks the visual motif of light across time. |
| Visual metaphor of two gates + borrowed light (chosen) | Hand-painted 2D animated sequence following one character in a mustard-yellow jacket across three ages | Visualises abstract statistics (3% university, 18% software) without text clutter and resolves full circle on the same hillside lane. |
| Music video with lyrics | Original song carrying the whole story | Spoken narration carries the specific milestones and statistics more clearly on phone speakers. |

## 3. Why each shot exists

Every shot's reason is enforced in `storyboard.json` (`shots[].reason`).

| Shot | Size | Planned length | Reason |
| --- | --- | --- | --- |
| `s01` | `extreme_wide` | 6 s | Establishes place and the world of limited access. |
| `s02` | `medium` | 7 s | Introduces the borrowed-light motif and the character's curiosity. |
| `s03` | `medium_close` | 8 s | Origin of the passion: learning by taking apart and repairing. |
| `s04` | `medium` | 7 s | Emotional core: wanting without owning. |
| `s05` | `wide` | 8 s | Visualises the 3% statistic without any text on screen. |
| `s06` | `wide` | 8 s | The second competition, shown as a narrow door. |
| `s07` | `medium` | 7 s | Contrast with shot 02: now the screen light is his own. |
| `s08` | `wide` | 8 s | Proof of skill and persistence (500+ problems, ICPC national 2nd place). |
| `s09` | `wide` | 8 s | Shows the destination: AI, machine learning, backend and data work. |
| `s10` | `wide` | 8 s | Full circle: borrowed light becomes shared light. Leaves the audience with an invitation. |

## 4. Test 1: the radio cut

The radio cut (`make radio` / `uv run python -m pipeline radio`) plays the narration over a placeholder pad on a black screen before any picture is finalised.

*Pending user test with at least 3 people from the intended audience.*

- **Date and time:**
- **Storyboard commit that was tested:**
- **How it was shared:**

| Person (initials) | Relationship to audience | How they listened |
| --- | --- | --- |
|  |  |  |
|  |  |  |
|  |  |  |

**Questions asked**

1. What was the film about?
2. Which line moved you?
3. Did the statistics (3% and 18%) land clearly?
4. What confused you or dragged?

**What they said**

| Person | What they said |
| --- | --- |
|  |  |

**What changed because of it**

| Change to the storyboard | Because | Commit |
| --- | --- | --- |
|  |  |  |

## 5. Test 2: the near-final cut

*Pending user test with at least 3 people from the intended audience.*

- **Date and time:**
- **Storyboard commit that was tested:**
- **Which version was shown:** (vertical 9:16 or horizontal 16:9, on which device)

| Person (initials) | Relationship to audience | In test 1 as well? |
| --- | --- | --- |
|  |  |  |
|  |  |  |
|  |  |  |

**Questions asked**

1. What is this film about, and what did you feel at the end?
2. Did the character in the mustard-yellow jacket read as the same person across all three ages?
3. Could you read the burned-in subtitles comfortably in the 9:16 frame, and hear every word over the score?
4. Would you share this? With whom?

**What they said**

| Person | What they said |
| --- | --- |
|  |  |

**What changed because of it**

| Change | Because | Commit |
| --- | --- | --- |
|  |  |  |
