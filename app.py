import streamlit as st
import pandas as pd
import joblib
import pickle

st.title("Movie Recommendation App")

# Load the dataset
with open('movies.pickle', 'rb') as f:
    movies = pickle.load(f)
    
similarity = joblib.load('similarity.joblib')

def recommend(movie):
  movie_index=movies[movies['title']==movie].index[0]
  recommendation=similarity[movie_index]
  movie_list=sorted(enumerate(recommendation),reverse=True,key=lambda x:x[1])[1:6]
  recommendations=[]
  for i in movie_list:
    recommendations.append(movies.iloc[i[0]].title)
  return recommendations



nm=st.selectbox("Select a movie:", movies['title'].values)

if st.button("Recommend"):
    st.write("The recommended movies are:")
    recommendations = recommend(nm)
    for movie in recommendations:
        st.write(movie)
  