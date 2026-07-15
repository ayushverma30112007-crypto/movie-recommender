"""
app.py
------
Streamlit web app for the Content-Based Movie Recommendation System.

Run locally with:  streamlit run app.py
"""

import streamlit as st
from recommender import MovieRecommender

st.set_page_config(page_title="Movie Recommender", page_icon="🎬", layout="centered")

st.title("🎬 Movie Recommendation System")
st.write(
    "Pick a movie you like and get similar recommendations, based on "
    "genre, keywords, cast and director (content-based filtering)."
)


@st.cache_resource
def get_recommender():
    return MovieRecommender("movies.csv")


rec = get_recommender()
all_titles = rec.get_all_titles()

selected_title = st.selectbox(
    "Search for a movie you like:",
    options=all_titles,
    index=all_titles.index("The Dark Knight") if "The Dark Knight" in all_titles else 0,
)

top_n = st.slider("Number of recommendations", min_value=3, max_value=15, value=8)

if st.button("Get Recommendations", type="primary"):
    matched_title, results = rec.recommend(selected_title, top_n=top_n)

    if not results:
        st.error("Sorry, couldn't find a close match for that title.")
    else:
        st.subheader(f"Because you liked *{matched_title}*:")
        for r in results:
            with st.container(border=True):
                col1, col2 = st.columns([3, 1])
                with col1:
                    st.markdown(f"**{r['Movie_Title']}**  ({r['Movie_Release_Date']})")
                    st.caption(r["Movie_Genre"])
                with col2:
                    st.metric("Match", f"{r['similarity'] * 100:.0f}%")
                    st.caption(f"⭐ {r['Movie_Vote']}/10")

st.divider()
st.caption(
    "Content-based recommender using TF-IDF + cosine similarity | "
    "Built with scikit-learn + Streamlit"
)
