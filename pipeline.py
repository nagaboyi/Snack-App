import requests
import pandas as pd
import os
import time
from dotenv import load_dotenv

# Read our secrets file (.env) so the secrets stay out of the code
load_dotenv()
HEADERS = {'User-Agent': os.getenv('USER_AGENT', 'SnackApp/1.0')}
KEY = os.getenv('API_KEY')            # TVmaze needs no key; a real key would go here
if KEY:
    HEADERS['Authorization'] = 'Bearer ' + KEY


def get_data():
    shows = pd.read_csv('data/netflix_india_tv.csv')
    try:
        rows = []
        for title in shows['title']:
            r = requests.get('https://api.tvmaze.com/singlesearch/shows',
                             params={'q': title}, headers=HEADERS, timeout=10)
            if r.status_code == 200:
                rows.append(dict(r.json(), query=title))
            time.sleep(0.6)                       # small pause: be polite
        api = pd.json_normalize(rows)
        api = api[['query', 'genres', 'averageRuntime', 'rating.average']]
        api.columns = ['query', 'genres', 'runtime', 'score']
        api['genre'] = api['genres'].str[0]       # first genre only
        data = shows.merge(api, left_on='title', right_on='query', how='left')
        print('Live data: ratings found for', len(rows), 'shows')
    except Exception as error:
        print('API failed:', error)
        print('Using the backup file instead (data/ratings_backup.csv)')
        data = pd.read_csv('data/ratings_backup.csv')
    return data
 

def clean_data(data):
    df = data[['title', 'release_year', 'rating', 'duration', 'genre', 'runtime', 'score']].copy()
    df['seasons'] = df['duration'].str.split(' ').str[0].astype(int)   # '2 Seasons' -> 2
    before = len(df)
    df = df.dropna(subset=['score'])              # no score = nothing to study
    print('Rows:', before, '->', len(df))
    df['runtime'] = df['runtime'].fillna(df['runtime'].median())
    df['genre'] = df['genre'].fillna('Unknown')
    return df.drop(columns='duration')


def explore(df):
    print('One row = one show. Rows:', len(df))
    print('Missing values:', df.isna().sum().sum())
    print(df[['release_year', 'seasons', 'runtime', 'score']].corr()['score'].round(2))
    print('Best show:', df.sort_values('score').iloc[-1]['title'])

# Run all three steps, then save the result for the web page
data = get_data()
df = clean_data(data)
explore(df)
df.to_csv('data/shows_clean.csv', index=False)
print('Saved data/shows_clean.csv')

