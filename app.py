# app.py: a web page for our clean table
# Run it with:   streamlit run app.py   (run python pipeline.py first)
import pandas as pd
import streamlit as st

st.title("India TV show explorer")
st.write("Indian shows on Netflix, with ratings from TVmaze.com")

df = pd.read_csv('data/shows_clean.csv')

# Filters on the left side
genre = st.sidebar.selectbox('Genre', ['All'] + sorted(df['genre'].unique()))
min_score = st.sidebar.slider('Minimum score', 0.0, 10.0, 0.0)

if genre != 'All':
    df = df[df['genre'] == genre]
df = df[df['score'] >= min_score]

# Stop politely if nothing matches
if df.empty:
    st.warning('No shows match. Try a lower score.')
    st.stop()

st.write('Shows found:', len(df))
df['release_year'] = df['release_year'].astype(str)    # show the year without a comma
st.dataframe(df)

st.subheader('Score of each show')
st.bar_chart(df.set_index('title')['score'])

st.subheader('Average score by maturity rating')
st.bar_chart(df.groupby('rating')['score'].mean())