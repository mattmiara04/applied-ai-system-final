import sys
import os
import pytest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from recommender import validate_inputs, score_song, recommend_songs, load_songs, get_recommendations


@pytest.fixture
def songs():
    return load_songs()


def make_song(genre="pop", mood="happy", energy=0.75, activity="party"):
    return {
        "id": "0",
        "title": "Test Song",
        "artist": "Test Artist",
        "genre": genre,
        "mood": mood,
        "energy": energy,
        "tempo_bpm": 120.0,
        "valence": 0.5,
        "danceability": 0.5,
        "acousticness": 0.1,
        "activity": activity,
    }


# ── Guardrail tests ──────────────────────────────────────────────────────────

def test_blank_mood_returns_error():
    errors = validate_inputs("", "pop", "chill")
    assert any("mood" in e.lower() for e in errors)


def test_blank_genre_returns_error():
    errors = validate_inputs("happy", "", "chill")
    assert any("genre" in e.lower() for e in errors)


def test_blank_activity_returns_error():
    errors = validate_inputs("happy", "pop", "")
    assert any("activity" in e.lower() for e in errors)


def test_all_blank_returns_multiple_errors():
    errors = validate_inputs("", "", "")
    assert len(errors) >= 3


# ── Scoring logic tests ──────────────────────────────────────────────────────

def test_genre_match_adds_two_points():
    user_prefs = {"mood": "happy", "genre": "pop", "activity": "party", "artist": ""}
    song_match = make_song(genre="pop", mood="sad")
    song_no_match = make_song(genre="rock", mood="sad")

    score_match, _ = score_song(user_prefs, song_match)
    score_no_match, _ = score_song(user_prefs, song_no_match)
    assert score_match == score_no_match + 2.0


def test_mood_match_adds_two_points():
    user_prefs = {"mood": "happy", "genre": "edm", "activity": "study", "artist": ""}
    song_match = make_song(genre="pop", mood="happy", energy=0.75)
    song_no_match = make_song(genre="pop", mood="sad", energy=0.75)

    score_match, _ = score_song(user_prefs, song_match)
    score_no_match, _ = score_song(user_prefs, song_no_match)
    assert score_match == score_no_match + 2.0


def test_activity_match_adds_points():
    user_prefs = {"mood": "happy", "genre": "edm", "activity": "party", "artist": ""}
    song_match = make_song(activity="party")
    song_no_match = make_song(activity="study")

    score_match, _ = score_song(user_prefs, song_match)
    score_no_match, _ = score_song(user_prefs, song_no_match)
    assert score_match > score_no_match


def test_favorite_artist_adds_bonus_point():
    user_prefs = {"mood": "chill", "genre": "hip-hop", "activity": "chill", "artist": "drake"}
    song = make_song()
    song["artist"] = "Drake"

    score_with_artist, _ = score_song(user_prefs, song)

    user_prefs_no_artist = {**user_prefs, "artist": ""}
    score_no_artist, _ = score_song(user_prefs_no_artist, song)

    assert score_with_artist == score_no_artist + 1.0


# ── Output tests ─────────────────────────────────────────────────────────────

def test_returns_exactly_three_results(songs):
    user_prefs = {"mood": "happy", "genre": "pop", "activity": "party", "artist": ""}
    results = recommend_songs(user_prefs, songs, k=3)
    assert len(results) == 3


def test_confidence_is_between_0_and_100(songs):
    user_prefs = {"mood": "focused", "genre": "lofi", "activity": "study", "artist": ""}
    results = recommend_songs(user_prefs, songs, k=3)
    for rec in results:
        assert 0 <= rec["confidence"] <= 100


def test_each_result_has_at_least_one_reason(songs):
    user_prefs = {"mood": "chill", "genre": "lofi", "activity": "study", "artist": ""}
    results = recommend_songs(user_prefs, songs, k=3)
    for rec in results:
        assert len(rec["reasons"]) >= 1


def test_no_crash_when_no_exact_match(songs):
    # Intentionally mismatched combo — should still return 3 results without crashing
    user_prefs = {"mood": "sad", "genre": "edm", "activity": "study", "artist": ""}
    results = recommend_songs(user_prefs, songs, k=3)
    assert len(results) == 3


def test_get_recommendations_returns_error_for_blank_inputs():
    result = get_recommendations("", "", "")
    assert len(result["error"]) > 0
    assert result["results"] == []


def test_get_recommendations_returns_results_for_valid_inputs():
    result = get_recommendations("happy", "pop", "party")
    assert result["error"] == []
    assert len(result["results"]) == 3
