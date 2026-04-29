import streamlit as st
from recommender import get_recommendations, VALID_MOODS, VALID_GENRES, VALID_ACTIVITIES

st.set_page_config(
    page_title="SuperSickMusicFinder9000",
    page_icon="🎵",
    layout="centered",
)

st.title("🎵 SuperSickMusicFinder9000")
st.caption("AI-Powered Music Recommendations — AI110 Final Project")
st.divider()

col1, col2 = st.columns(2)

with col1:
    mood = st.selectbox(
        "How are you feeling?",
        options=[""] + [m.title() for m in VALID_MOODS],
    )
    activity = st.selectbox(
        "What are you doing?",
        options=[""] + [a.title() for a in VALID_ACTIVITIES],
    )

with col2:
    genre = st.selectbox(
        "Favorite genre?",
        options=[""] + [g.title() for g in VALID_GENRES],
    )
    artist = st.text_input(
        "Favorite artist? (optional)",
        placeholder="e.g. Drake, Dua Lipa",
    )

st.divider()

if st.button("🎧 Find My Songs", use_container_width=True, type="primary"):
    result = get_recommendations(mood, genre, activity, artist)

    if result["error"]:
        for err in result["error"]:
            st.error(f"⚠️ {err}")
    else:
        top_confidence = result["results"][0]["confidence"] if result["results"] else 0
        if top_confidence < 40:
            st.warning(
                "⚠️ Low confidence — we couldn't find a great match. "
                "Try adjusting your mood, genre, or activity!"
            )

        st.subheader("🎶 Your Top 3 Picks")

        for i, rec in enumerate(result["results"], 1):
            song = rec["song"]
            confidence = rec["confidence"]
            reasons = rec["reasons"]

            with st.container(border=True):
                left, right = st.columns([3, 1])

                with left:
                    st.markdown(f"### #{i} — {song['title']}")
                    st.markdown(f"**Artist:** {song['artist']}")
                    st.caption(
                        f"Genre: {song['genre'].title()}  |  "
                        f"Mood: {song['mood'].title()}  |  "
                        f"Activity: {song.get('activity', '?').title()}"
                    )
                    st.markdown("**Why this song?**")
                    for reason in reasons:
                        st.markdown(f"- {reason}")

                with right:
                    st.metric("Confidence", f"{confidence}%")
                    st.progress(confidence / 100)

st.divider()
st.caption("Built by Matt · AI110 · SuperSickMusicFinder9000")
