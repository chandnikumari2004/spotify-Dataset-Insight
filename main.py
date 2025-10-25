import pandas as pd
import matplotlib.pyplot as plt
df=pd.read_csv('spotify_dataset_100rows.csv')
# print(df.info())
# print(df.nunique())
# print(df['artist_name'].value_counts())

# Most popular genres, artists, or songs
# print(df['artist_name'].value_counts().head(1))
# print(df['genre'].value_counts().head(1))
# print(df['album_name'].value_counts().head(1))

# Average song duration, energy, or danceability:
df['duration_min'] = df['duration_ms'] / 60000

# Optional: round to 2 decimal places
df['duration_min'] = df['duration_min'].round(2)

genre_pop = df.groupby('genre')['popularity'].mean().sort_values(ascending=False)
genre_pop.plot(kind='bar', title='Average Popularity by Genre')
plt.ylabel('Popularity')
plt.xlabel('Genre')
plt.savefig('genre&popul.png')
plt.show()

# song_dur=df.groupby('release_year')['duration_min'].mean()
# song_dur.plot(kind='line',marker='o')
# plt.title('Average Song Duration Over Years')
# plt.ylabel('Minutes')
# plt.savefig('relaseyr&dur_min.png')
# plt.show()
# plt.scatter(df['energy'], df['danceability'], color='purple')
# plt.title('Energy vs Danceability')
# plt.xlabel('Energy')
# plt.ylabel('Danceability')
# plt.savefig('dance&energyrel.png')
# plt.show()

# year_pop = df.groupby('release_year')['popularity'].mean()
# year_pop.plot(kind='line', marker='o', color='blue')
# plt.title('Average Popularity by Release Year')
# plt.xlabel('Release Year')
# plt.ylabel('Popularity')
# plt.savefig('releaseyear&popul.png')
# plt.show()