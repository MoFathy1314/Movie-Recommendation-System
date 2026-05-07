import streamlit as st
import pickle
import pandas as pd

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="Movie Recommender",
    page_icon="🎬",
    layout="wide"
)

# ---------------- LOAD DATA ----------------
movies = pickle.load(open('movies.pkl', 'rb'))
similarity = pickle.load(open('similarity.pkl', 'rb'))

# ---------------- CUSTOM CSS ----------------
st.markdown("""
<style>

body {
    background-color: #0E1117;
}

.main {
    background-color: #0E1117;
    color: white;
}

.title {
    text-align: center;
    font-size: 65px;
    font-weight: bold;
    color: white;
    margin-top: -40px;
}

.subtitle {
    text-align: center;
    color: #AAAAAA;
    font-size: 22px;
    margin-bottom: 40px;
}

.stSelectbox label {
    color: white !important;
    font-size: 22px;
    font-weight: bold;
}

div.stButton > button {
    width: 100%;
    background: linear-gradient(to right, #E50914, #ff4b2b);
    color: white;
    border-radius: 12px;
    height: 3.5em;
    font-size: 20px;
    font-weight: bold;
    border: none;
    transition: 0.3s;
}

div.stButton > button:hover {
    transform: scale(1.03);
    background: linear-gradient(to right, #ff4b2b, #E50914);
}

.movie-card {
    background-color: #1c1f26;
    padding: 25px;
    border-radius: 15px;
    text-align: center;
    font-size: 20px;
    font-weight: bold;
    color: white;
    margin-top: 15px;
    box-shadow: 0px 4px 15px rgba(0,0,0,0.5);
    transition: 0.3s;
    border: 1px solid #333;
}

.movie-card:hover {
    transform: translateY(-8px);
    border: 1px solid #E50914;
}

</style>
""", unsafe_allow_html=True)

# ---------------- RECOMMEND FUNCTION ----------------
def recommend(movie):

    movie_index = movies[movies['title'] == movie].index[0]

    distances = similarity[movie_index]

    movies_list = sorted(
        list(enumerate(distances)),
        reverse=True,
        key=lambda x: x[1]
    )[1:6]

    recommended_movies = []

    for i in movies_list:
        recommended_movies.append(movies.iloc[i[0]].title)

    return recommended_movies

# ---------------- HEADER ----------------
st.markdown(
    "<div class='title'>🎬 Movie Recommendation System</div>",
    unsafe_allow_html=True
)

st.markdown(
    "<div class='subtitle'>Find movies similar to your favorite ones 🍿</div>",
    unsafe_allow_html=True
)

# ---------------- SELECT MOVIE ----------------
selected_movie = st.selectbox(
    "Choose Your Favorite Movie",
    movies['title'].values
)

# ---------------- BUTTON ----------------
if st.button("🚀 Show Recommendations"):

    recommendations = recommend(selected_movie)

    st.write("")
    st.subheader("🔥 Recommended Movies")

    col1, col2, col3, col4, col5 = st.columns(5)

    with col1:
        st.markdown(f"<div class='movie-card'>{recommendations[0]}</div>", unsafe_allow_html=True)

    with col2:
        st.markdown(f"<div class='movie-card'>{recommendations[1]}</div>", unsafe_allow_html=True)

    with col3:
        st.markdown(f"<div class='movie-card'>{recommendations[2]}</div>", unsafe_allow_html=True)

    with col4:
        st.markdown(f"<div class='movie-card'>{recommendations[3]}</div>", unsafe_allow_html=True)

    with col5:
        st.markdown(f"<div class='movie-card'>{recommendations[4]}</div>", unsafe_allow_html=True)