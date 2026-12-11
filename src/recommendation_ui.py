"""
recommendation_ui.py  -  Member 2 (Cemre Ilke Aldemir)
Streamlit component that lists the 5 recommended movies.

Integration (Member 4's app.py):
    from recommendation_ui import render_recommendations
    recs = render_recommendations(selected_movie_id)   # returns the DataFrame
    # st.session_state["selected_recommendation"] holds the movie the user clicked.
"""

import pandas as pd
import streamlit as st

try:
    from src.recommender import get_recommendations, load_data, load_model
except ImportError:
    from recommender import get_recommendations, load_data, load_model


@st.cache_resource
def _load_resources():
    return load_data(), load_model()


def _genres_text(genres) -> str:
    if isinstance(genres, str):
        return genres.replace("|", " · ")
    try:
        return " · ".join(str(g) for g in genres)
    except TypeError:
        return str(genres)


def render_recommendations(movie_id: int, n: int = 5, recs: pd.DataFrame = None):
    """
    Show the n nearest movies for the selected movie.
    Pass `recs` if Member 4 already filtered the list (genre / year filters).
    Returns the recommendation DataFrame (or None).
    """
    df, bundle = _load_resources()

    if recs is None:
        with st.spinner("Finding similar movies..."):
            recs = get_recommendations(movie_id=movie_id, n=n, df=df, bundle=bundle)

    if recs is None or recs.empty:
        st.warning("No recommendations found for this movie.")
        return None

    st.subheader("Recommended for you")

    # --- Best match (highlighted) -------------------------------------
    best = recs.iloc[0]
    with st.container(border=True):
        st.markdown("🏆 **Best match**")
        st.markdown(f"### {best['title']}")
        st.caption(f"{best['year']}  |  {_genres_text(best['genres'])}")
        st.progress(float(best["similarity"]), text=f"Similarity: {best['similarity']:.0%}")

    # --- Other recommendations ----------------------------------------
    for rank, (_, row) in enumerate(recs.iloc[1:].iterrows(), start=2):
        with st.container(border=True):
            c1, c2 = st.columns([3, 2])
            with c1:
                st.markdown(f"**{rank}. {row['title']}**")
                st.caption(f"{row['year']}  |  {_genres_text(row['genres'])}")
            with c2:
                st.progress(float(row["similarity"]), text=f"{row['similarity']:.0%}")

    # --- Interactive detail selection ---------------------------------
    st.divider()
    st.markdown("**Explore a recommendation**")

    options = recs["movieId"].tolist()
    labels = dict(zip(recs["movieId"], recs["title"]))

    # default to the best match so the detail area is never empty
    st.session_state.setdefault("selected_recommendation", options[0])
    if st.session_state["selected_recommendation"] not in options:
        st.session_state["selected_recommendation"] = options[0]

    st.selectbox(
        "Choose a movie to see its details",
        options=options,
        format_func=lambda mid: labels[mid],
        key="selected_recommendation",
    )

    chosen = recs[recs["movieId"] == st.session_state["selected_recommendation"]].iloc[0]
    st.info(
        f"**{chosen['title']}** ({chosen['year']})  \n"
        f"Genres: {_genres_text(chosen['genres'])}  \n"
        f"Similarity: {chosen['similarity']:.0%}"
    )
    return recs


# Standalone test:  streamlit run recommendation_ui.py
if __name__ == "__main__":
    st.set_page_config(page_title="NextScene - Recommendations", layout="centered")
    data, _ = _load_resources()
    title = st.selectbox("Pick a movie", data["title"].tolist())
    mid = int(data.loc[data["title"] == title, "movieId"].iloc[0])
    render_recommendations(mid)
