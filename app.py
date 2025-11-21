
import streamlit as st
import pandas as pd
import requests
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

st.set_page_config(page_title="Telugu Movie Recommender", layout="wide")

# Read TMDB API key from Streamlit secrets
TMDB_API_KEY = st.secrets.get("TMDB_API_KEY", None)

if TMDB_API_KEY is None:
    st.error("TMDB_API_KEY is not set. Please add it in Streamlit Cloud secrets.")

@st.cache_data
def load_data():
    df = pd.read_csv("telugu_movies.csv")
    df["tags"] = df["genre"].fillna("") + " " + df["description"].fillna("")
    return df

df = load_data()

@st.cache_resource
def create_similarity_matrix(df):
    tfidf = TfidfVectorizer(stop_words="english")
    vectors = tfidf.fit_transform(df["tags"])
    similarity = cosine_similarity(vectors)
    return similarity

similarity = create_similarity_matrix(df)

def get_tmdb_poster(title):
    """Fetch poster URL from TMDB for a given movie title."""
    if not TMDB_API_KEY:
        return None

    try:
        url = "https://api.themoviedb.org/3/search/movie"
        params = {
            "api_key": TMDB_API_KEY,
            "query": title,
            "language": "te-IN",  # Telugu first
            "include_adult": "false",
        }
        resp = requests.get(url, params=params, timeout=5)
        data = resp.json()
        results = data.get("results", [])
        if not results:
            # fallback to English search
            params["language"] = "en-US"
            resp = requests.get(url, params=params, timeout=5)
            data = resp.json()
            results = data.get("results", [])
            if not results:
                return None
        poster_path = results[0].get("poster_path")
        if not poster_path:
            return None
        return f"https://image.tmdb.org/t/p/w500{poster_path}"
    except Exception:
        return None

def recommend(movie, top_n=5):
    index = df[df["title"] == movie].index[0]
    distances = similarity[index]
    movie_list = sorted(
        list(enumerate(distances)),
        key=lambda x: x[1],
        reverse=True
    )[1 : top_n + 1]
    recommendations = df.iloc[[i[0] for i in movie_list]].reset_index(drop=True)
    return recommendations

st.title("🎬 Telugu Movie Recommendation System")
st.write("Select a Telugu movie to see similar movies, with posters fetched from TMDB.")

col_left, col_right = st.columns([1, 2])

with col_left:
    selected_movie = st.selectbox("Choose a Telugu Movie:", df["title"].values)

    if st.button("Recommend"):
        recs = recommend(selected_movie)

        # Show selected movie with poster
        st.subheader("Selected Movie")
        sel_poster = get_tmdb_poster(selected_movie)
        if sel_poster:
            st.image(sel_poster, use_column_width=True)
        st.markdown(f"**{selected_movie}**")

        # Show recommendations with posters
        with col_right:
            st.subheader("Recommended Movies")
            for _, row in recs.iterrows():
                title = row["title"]
                poster = get_tmdb_poster(title)
                rec_col = st.container()
                with rec_col:
                    st.markdown(f"### {title}")
                    if poster:
                        st.image(poster, width=200)
                    else:
                        st.caption("Poster not available")
