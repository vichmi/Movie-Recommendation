import pandas as pd

input_movie = input("Enter a movie: ")

df = pd.read_csv("./ml-1m/movies.dat", sep="::", header=None, engine='python', names=['MovieId', "Title", "Genres"], encoding='latin-1')


# Basic searching O(n) algorithm
# results = [res for res in df['Title'] if input_movie.lower() in res.lower()]
results = [i for i in range(len(df)) if input_movie.lower() in df['Title'][i].lower()]
print("-- Select your movie -- ")
for i in results:
    print(f'{df.iloc[i]['MovieId']}. {df.iloc[i]['Title']}')
selection_index = int(input())
selected_movie = df.iloc[selection_index]['MovieId']
genres = df.loc[df['MovieId'] == selection_index, 'Genres'].values[0]
# print(f'!! {df.loc[df['MovieId'] == selection_index, 'Title'].values[0]}')
# print(genres)

df_ratings = pd.read_csv('./ml-1m/ratings.dat', sep='::', header=None, engine='python', names=['UserId', 'MovieId', 'Rating', 'Timestamp'])
results = df_ratings[df_ratings['MovieId']==selected_movie].sort_values(by='Rating', ascending=False)

films_to_watch = dict()
movieid_to_genres = dict(zip(df['MovieId'], df['Genres']))
ratings_by_user = df_ratings.groupby('UserId')

for idx, res in results.iterrows():
    if res['Rating'] < 3:
        break
    userId = res['UserId']
    filtered = ratings_by_user.get_group(userId).sort_values(by='Rating', ascending=False)
    count = 0
    for idx2, f in filtered.iterrows():
        if count > 100:
            break
        if f['MovieId'] == selected_movie:
            continue
        if movieid_to_genres[f['MovieId']] != genres:
            continue
        count += 1
        films_to_watch[f['MovieId']] = films_to_watch.get(f['MovieId'], 0) + f['Rating']


top_movies = [movie_id for movie_id, rating in films_to_watch.items()]

top_5 = sorted(films_to_watch.items(), key=lambda x: x[1], reverse=True)[:5]
top_5_titles = [df.loc[df['MovieId'] == movie_id, 'Title'].values[0] for movie_id, rating in top_5]
print('====================')
print(top_5_titles)
print('====================')