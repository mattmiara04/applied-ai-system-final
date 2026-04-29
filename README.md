# 🎵 SuperSickMusicFinder9000

An AI-powered music recommendation app built with Python and Streamlit for the AI110 final project.

---

## Project Summary

SuperSickMusicFinder9000 recommends songs based on how you're feeling, what genre you like, and what you're doing. The user fills out a simple form — mood, genre, activity, and an optional favorite artist — and the system scores every song in its catalog, returns the top 3 matches, shows a confidence score for each, and explains why each song was picked.

The system is designed to be transparent: every recommendation comes from a clear scoring rule, not a black-box model.

---

## Original Module 3 Project

The Module 3 project was a music recommender simulation built as a command-line Python script. The goals were to:

- Represent songs and user taste profiles as structured data
- Design a scoring rule that turns that data into ranked recommendations
- Evaluate what the system gets right and wrong
- Reflect on how it mirrors real-world AI recommenders

That version used three hardcoded user profiles (Happy Pop, Chill Lofi, Intense Rock) and printed recommendations to the terminal. There was no user interface, no live input, and no confidence feedback.

This final project upgrades that foundation into a full interactive app with a Streamlit UI, live user input from dropdowns, a 30-song catalog with an activity dimension, confidence scores, per-song explanations, and input guardrails.

---

## AI Feature Used

**Content-Based Filtering with Weighted Scoring**

SuperSickMusicFinder9000 uses a rule-based AI technique called content-based filtering. The system matches user preferences against song attributes — genre, mood, activity, and energy level — and assigns a numeric score to each song. Songs with higher scores are recommended first.

The scoring weights were designed intentionally:

| Factor          | Points |
|-----------------|--------|
| Genre match     | 2.0    |
| Mood match      | 2.0    |
| Activity match  | 1.5    |
| Energy match    | up to 2.0 |
| Artist bonus    | 1.0    |

Energy scoring uses a mood-to-energy map (e.g., "energetic" targets 0.90, "chill" targets 0.35) so the system rewards songs that feel right even when they don't share an exact label match.

Confidence is calculated as a percentage: `score / max_possible_score × 100`. A score below 40% triggers a low-confidence warning.

---

## Architecture Overview

```
app.py              — Streamlit user interface
recommender.py      — Scoring engine, validation, recommendation logic
songs.csv           — 30-song catalog with genre, mood, energy, activity
test_recommender.py — Automated reliability tests
```

**Data flow:**
1. User fills in mood, genre, activity, and optional artist in the Streamlit form
2. `validate_inputs()` checks for blank or unrecognized values
3. `load_songs()` reads `songs.csv` into a list of song dictionaries
4. `score_song()` runs each song through the scoring algorithm
5. `recommend_songs()` sorts by score and calculates confidence percentages
6. Streamlit displays the top 3 results with confidence meters and explanations

---

## Setup Instructions

**Requirements:** Python 3.8+

1. Install dependencies:

```bash
pip install -r requirements.txt
```

2. Run the Streamlit app:

```bash
streamlit run app.py
```

3. Open your browser to `http://localhost:8501`

**Run the tests:**

```bash
pytest test_recommender.py -v
```

---

## Sample Interactions

**Input:** Mood: Energetic | Genre: EDM | Activity: Party  
**Output:**
- #1 Animals — Martin Garrix (Confidence: 97%) — Genre match: EDM, Mood match: Energetic, Great for: Party, Energy level fits your mood
- #2 Levels — Avicii (Confidence: 93%) — Genre match: EDM, Mood match: Energetic, Great for: Party
- #3 Titanium — David Guetta (Confidence: 65%) — Genre match: EDM, Great for: Workout, Energy level fits your mood

---

**Input:** Mood: Focused | Genre: Lofi | Activity: Study  
**Output:**
- #1 Late Night Study — Chillhop Music (Confidence: 100%) — Genre match: Lofi, Mood match: Focused, Great for: Study, Energy level fits your mood
- #2 Rainy Day Vibes — Lofi Beats (Confidence: 73%) — Genre match: Lofi, Great for: Study
- #3 So What — Miles Davis (Confidence: 60%) — Mood match: Focused, Great for: Study

---

**Input:** Mood: (blank) | Genre: Pop | Activity: Chill  
**Output:** ⚠️ Please select a mood.

---

**Input:** Mood: Sad | Genre: EDM | Activity: Study *(mismatched combo)*  
**Output:** ⚠️ Low confidence — we couldn't find a great match. Try adjusting your inputs! (results still shown)

---

## Testing Summary

The test suite in `test_recommender.py` contains 11 automated tests covering:

| Category       | Tests |
|----------------|-------|
| Guardrails     | Blank mood, blank genre, blank activity, all fields blank |
| Scoring logic  | Genre adds 2 pts, mood adds 2 pts, activity adds points, artist adds 1 pt |
| Output quality | Returns exactly 3 results, confidence in range, each result has a reason |
| Edge cases     | No crash on mismatched combo, full pipeline with valid/invalid inputs |

Run with: `pytest test_recommender.py -v`

---

## Design Decisions

**Why dropdowns instead of free text?**  
Free text input introduces spelling errors and vague phrases like "kind of happy." Dropdowns give users clear options and make the system predictable and reliable.

**Why a 30-song CSV instead of an API?**  
A local CSV keeps the system fast, simple, and easy to explain. It also makes the data transparent — you can open the file and see every song the system could recommend.

**Why show confidence scores?**  
Confidence makes the system honest. When a match is good, the user sees 90%+. When the system is guessing, it shows 30% and warns the user. This is more useful than pretending every recommendation is equally confident.

**Why energy uses a mood-to-target-energy map instead of user input?**  
Asking users for a target energy value (0.0–1.0) is not intuitive. Mapping mood labels to energy values automatically (e.g., "energetic" → 0.90) makes the form simpler while still rewarding songs with the right feel.

**Why keep scoring in one function?**  
A single `score_song()` function is easy to test, easy to explain, and easy to modify. Each scoring rule is one `if` block with a clear point value.

---

## Limitations and Bias

- **Small catalog (30 songs):** The system can only recommend from what it knows. Unusual genre/mood/activity combos may return weak matches.
- **Western music bias:** The dataset is dominated by English-language Western pop, rock, and EDM. Users who listen to K-pop, Latin, or classical music will find few good matches.
- **Fixed taste assumption:** The system treats mood as a single stable state. Real listeners shift moods mid-playlist and have more complex tastes than one genre or mood label.
- **Hand-tuned weights:** The scoring weights were chosen by the developer. Different weight choices would produce different rankings — there is no objective "correct" weighting.
- **Energy proxy:** The system uses mood to estimate target energy. Two users who both say "happy" may actually want very different energy levels.
- **No popularity or recency:** A song that just came out gets the same score as a classic. Niche or unknown artists are not disadvantaged or advantaged.

---

## Reflection

Building this project helped me understand that recommendation systems are fundamentally a design choice, not a discovery. Every number in the scoring formula — the 2.0 for genre, the 1.5 for activity, the energy multiplier — was decided by a person. That means the system reflects whoever designed it, not some objective truth about what music is "best."

The confidence score was the most valuable addition. Without it, the system acts equally certain whether the top song scored 7.5/7.5 or 2.0/7.5. Adding confidence forces the system to be honest about its own limitations, which feels more respectful of the user than false certainty.

The biggest limitation I noticed is that 30 songs is not nearly enough. Real recommenders work with millions of tracks, which means they can almost always find something that actually matches. With 30 songs, the system often has to return the "least bad" option rather than the right one. Expanding the catalog would be the single most impactful improvement.

This project also made me think about who gets represented in data. Every song I added to the CSV reflects my own exposure to music — mostly mainstream Western pop, rock, and EDM. A user who primarily listens to Afrobeats, Bollywood, or traditional folk music would find this system nearly useless. That gap is a real fairness problem in deployed recommenders, not just a limitation of a classroom project.

---
Loom Video Link:

https://www.loom.com/share/d5392168bb61436aa1fe0314bf97d7c0


*Built by Matt · AI110 · SuperSickMusicFinder9000*
