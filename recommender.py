import csv
import os

VALID_MOODS = ["happy", "sad", "chill", "energetic", "focused", "relaxed", "intense", "moody"]
VALID_GENRES = ["pop", "rock", "lofi", "jazz", "edm", "hip-hop", "indie", "ambient", "synthwave", "acoustic"]
VALID_ACTIVITIES = ["workout", "study", "relax", "party", "chill", "commute"]

# Target energy level for each mood — used to score how well a song's energy fits the vibe
MOOD_ENERGY_MAP = {
    "happy": 0.75,
    "sad": 0.25,
    "chill": 0.35,
    "energetic": 0.90,
    "focused": 0.50,
    "relaxed": 0.30,
    "intense": 0.88,
    "moody": 0.45,
}

# Maximum possible score without an artist bonus
MAX_SCORE = 7.5  # genre(2) + mood(2) + activity(1.5) + energy(2)


def load_songs(csv_path=None):
    if csv_path is None:
        csv_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "songs.csv")
    songs = []
    with open(csv_path, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            for col in ["energy", "tempo_bpm", "valence", "danceability", "acousticness"]:
                row[col] = float(row[col])
            songs.append(row)
    return songs


def validate_inputs(mood, genre, activity):
    errors = []
    if not mood or not mood.strip():
        errors.append("Please select a mood.")
    if not genre or not genre.strip():
        errors.append("Please select a genre.")
    if not activity or not activity.strip():
        errors.append("Please select an activity.")
    if mood and mood.strip().lower() not in VALID_MOODS:
        errors.append(f"'{mood}' is not a recognized mood. Try: {', '.join(VALID_MOODS)}")
    return errors


def score_song(user_prefs, song):
    score = 0.0
    reasons = []

    # Genre match gives 2 points
    if song["genre"].lower() == user_prefs["genre"]:
        score += 2.0
        reasons.append(f"Genre match: {song['genre'].title()}")

    # Mood match gives 2 points
    if song["mood"].lower() == user_prefs["mood"]:
        score += 2.0
        reasons.append(f"Mood match: {song['mood'].title()}")

    # Activity match gives 1.5 points
    if song.get("activity", "").lower() == user_prefs.get("activity", ""):
        score += 1.5
        reasons.append(f"Great for: {song.get('activity', '').title()}")

    # Energy similarity gives up to 2 points — closer to target = more points
    target_energy = MOOD_ENERGY_MAP.get(user_prefs["mood"], 0.5)
    energy_diff = abs(song["energy"] - target_energy)
    energy_score = max(0.0, 2.0 - energy_diff * 5)
    score += energy_score
    if energy_diff < 0.15:
        reasons.append("Energy level fits your mood")

    # Bonus point if the song is by the user's favorite artist
    artist = user_prefs.get("artist", "")
    if artist and artist.strip() and artist.lower() in song["artist"].lower():
        score += 1.0
        reasons.append(f"By your favorite artist: {song['artist']}")

    return round(score, 2), reasons


def recommend_songs(user_prefs, songs, k=3):
    scored = []
    for song in songs:
        score, reasons = score_song(user_prefs, song)
        scored.append((song, score, reasons))

    scored.sort(key=lambda x: x[1], reverse=True)

    has_artist = bool(user_prefs.get("artist", "").strip())
    max_score = MAX_SCORE + (1.0 if has_artist else 0)

    results = []
    for song, score, reasons in scored[:k]:
        confidence = round(min(score / max_score * 100, 100), 1)
        results.append({
            "song": song,
            "score": score,
            "confidence": confidence,
            "reasons": reasons if reasons else ["Closest available match"],
        })
    return results


def get_recommendations(mood, genre, activity, artist=""):
    errors = validate_inputs(mood, genre, activity)
    if errors:
        return {"error": errors, "results": []}

    user_prefs = {
        "mood": mood.strip().lower(),
        "genre": genre.strip().lower(),
        "activity": activity.strip().lower(),
        "artist": artist.strip().lower() if artist else "",
    }

    songs = load_songs()
    results = recommend_songs(user_prefs, songs, k=3)
    return {"error": [], "results": results}
