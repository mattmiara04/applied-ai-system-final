# Model Card: SuperSickMusicFinder9000

---

## Model / System Name

**SuperSickMusicFinder9000**  
Version 2.0 — AI110 Final Project

---

## Purpose

SuperSickMusicFinder9000 is a content-based music recommendation system. Given a user's current mood, preferred genre, current activity, and optional favorite artist, the system scores every song in its catalog and returns the top 3 matches with a confidence percentage and a plain-language explanation for each pick.

The system is designed for classroom demonstration. It is not intended for production or commercial use.

---

## Inputs

| Field           | Type     | Required | Options |
|-----------------|----------|----------|---------|
| Mood            | Dropdown | Yes      | Happy, Sad, Chill, Energetic, Focused, Relaxed, Intense, Moody |
| Genre           | Dropdown | Yes      | Pop, Rock, Lofi, Jazz, EDM, Hip-Hop, Indie, Ambient, Synthwave, Acoustic |
| Activity        | Dropdown | Yes      | Workout, Study, Relax, Party, Chill, Commute |
| Favorite Artist | Text     | No       | Any artist name (partial match accepted) |

Blank required inputs trigger a validation error and halt the recommendation process.

---

## Outputs

For each of the top 3 recommended songs, the system returns:

- **Song title and artist**
- **Genre, mood, and activity tags** from the catalog
- **Confidence score** (0–100%) — how well this song matches the user's input relative to the theoretical maximum score
- **Explanation list** — which specific factors contributed to the match (e.g., "Genre match: Lofi", "Great for: Study", "Energy level fits your mood")
- **Low-confidence warning** — displayed when the top result scores below 40%, indicating a poor match

---

## Intended Users

- Students in AI110 exploring how recommendation systems work
- Anyone curious about rule-based content filtering
- Developers looking for a simple, transparent scoring example

This system is **not** intended for real music discovery, commercial deployment, or any context where recommendation quality affects user experience at scale.

---

## How the Scoring Works

Each song receives points based on how closely it matches the user's preferences:

| Factor          | Maximum Points | How It's Calculated |
|-----------------|---------------|---------------------|
| Genre match     | 2.0           | Exact label match |
| Mood match      | 2.0           | Exact label match |
| Activity match  | 1.5           | Exact label match |
| Energy match    | 2.0           | Mood maps to a target energy; points decrease as the song's energy drifts away |
| Artist bonus    | 1.0           | Partial string match on artist name |

**Maximum possible score:** 7.5 (no artist) or 8.5 (with artist)

**Confidence:** `score / max_score × 100`, capped at 100%

Songs are sorted highest-to-lowest. The top 3 are returned. If no song matches at all, the three songs with the highest partial scores are returned with the note "Closest available match."

---

## Limitations

- **Small dataset:** The catalog contains 30 songs. Niche or uncommon preference combinations may produce weak matches.
- **No learning:** The system does not adapt to feedback or usage history. Every session starts fresh.
- **One mood at a time:** Users cannot express mixed or shifting moods. The system assumes a single stable preference state.
- **Fixed weights:** Scoring weights (genre = 2.0, mood = 2.0, etc.) were chosen manually. There is no training process.
- **No lyrics, tempo feel, or cultural context:** The system only uses the structured features in `songs.csv`. It cannot understand song narratives, regional identity, or listener memories.

---

## Bias Risks

| Risk | Description |
|------|-------------|
| **Cultural bias** | The 30-song catalog is dominated by mainstream Western pop, rock, EDM, and hip-hop. Users who listen to K-pop, Latin, Afrobeats, classical, or folk music will find poor matches. |
| **Genre label bias** | Genre labels are oversimplified. "Indie" covers a wide range of sounds that this system treats as a single category. |
| **Developer taste bias** | The songs in the catalog reflect the developer's music exposure. Songs from underrepresented genres or regions are absent not because they are worse, but because they were not added. |
| **Energy proxy bias** | The system maps mood labels to a fixed target energy value. Two users who both say "energetic" may want very different songs; the system treats them identically. |
| **Popularity blindness** | A 1970s folk song and a chart-topping hit this week are treated equally. The system cannot account for recency or cultural relevance. |

---

## Testing Results

The test suite (`test_recommender.py`) contains 11 automated tests:

| Test | Result |
|------|--------|
| Blank mood returns error | Pass |
| Blank genre returns error | Pass |
| Blank activity returns error | Pass |
| All blank returns multiple errors | Pass |
| Genre match adds exactly 2.0 points | Pass |
| Mood match adds exactly 2.0 points | Pass |
| Activity match adds points | Pass |
| Artist match adds exactly 1.0 points | Pass |
| Returns exactly 3 results for valid input | Pass |
| Confidence is between 0 and 100 | Pass |
| Each result has at least one reason | Pass |
| No crash on mismatched preferences | Pass |
| End-to-end: blank inputs return error list | Pass |
| End-to-end: valid inputs return 3 results | Pass |

Manual testing was also performed with the following profiles:

- **Energetic / EDM / Party** — top results were all EDM tracks with high energy; high confidence (90%+)
- **Focused / Lofi / Study** — top results were lofi study tracks; confidence 100% for the best match
- **Sad / EDM / Study** — intentional mismatch; low confidence warning triggered; results were distant matches
- **Happy / Pop / Chill with artist "Dua Lipa"** — Levitating rose to #1 due to artist bonus

---

## Ethical Concerns

**Recommendation systems shape what people listen to.** Even a small system like this one can reinforce narrow listening habits by always returning the same genre cluster. In a production recommender serving millions of users, these feedback loops concentrate attention on a small number of artists and marginalize diversity.

**Data reflects choices.** The songs in this catalog were chosen by the developer. That choice is not neutral — it determines whose music gets recommended and whose does not. A fair system would require deliberate effort to include underrepresented genres, regions, and languages.

**Confidence can be misleading.** A 40% confidence score sounds precise, but it is simply a ratio of the song's score to the maximum possible score. It does not mean the system is 40% likely to have found the right song for the user. Presenting this number without context could give users false confidence in the system's accuracy.

**This system should not be used to make decisions that affect artists or listeners at scale** without significant improvements to the dataset, fairness review, and user consent mechanisms.

---

*Built by Matt · AI110 · SuperSickMusicFinder9000*
