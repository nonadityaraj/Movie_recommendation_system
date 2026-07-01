import streamlit as st
import pickle

movies = pickle.load(open('./movie.pkl', 'rb'))
similarity = pickle.load(open('./similarity.pkl', 'rb'))
titles = movies['title'].values.tolist()


def recommend(movie):
    movie_index = titles.index(movie)
    distances = similarity[movie_index]
    movies_list = sorted(
        list(enumerate(distances)), reverse=True, key=lambda x: x[1]
    )[1:6]

    return [movies.iloc[i[0]]['title'] for i in movies_list]


st.title('Movie Recommender System')
select_movie_name = st.selectbox(
    'Select Movie',
    titles
)

if st.button('Recommend'):
    names = recommend(select_movie_name)
    for name in names:
        st.write(name)
