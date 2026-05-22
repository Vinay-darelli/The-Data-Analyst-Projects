import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# 1. Data Generation
def generate_netflix_data(n=3000):
    np.random.seed(42)
    show_ids = [f"s{i}" for i in range(1, n+1)]
    types = np.random.choice(['Movie', 'TV Show'], n, p=[0.7, 0.3])
    titles = [f"Title {i}" for i in range(1, n+1)]
    
    genres = ['Documentaries', 'Dramas', 'Comedies', 'Action & Adventure', 'Horror Movies', 'International TV Shows', 'Crime TV Shows', 'Kids\' TV']
    genre_list = np.random.choice(genres, n)
    
    release_years = np.random.randint(2000, 2025, n)
    ratings = np.random.choice(['PG-13', 'TV-MA', 'PG', 'TV-14', 'TV-PG', 'R'], n)
    
    durations = []
    for t in types:
        if t == 'Movie':
            durations.append(f"{np.random.randint(60, 180)} min")
        else:
            durations.append(f"{np.random.randint(1, 10)} Seasons")
            
    df = pd.DataFrame({
        'show_id': show_ids,
        'type': types,
        'title': titles,
        'release_year': release_years,
        'rating': ratings,
        'duration': durations,
        'listed_in': genre_list
    })
    return df

df = generate_netflix_data()
df.to_csv('/home/ubuntu/mastery_projects/netflix_analysis/netflix_data.csv', index=False)

# 2. Analysis & Visualization
plt.style.use('seaborn-v0_8-darkgrid')

# Content Type Distribution
plt.figure(figsize=(8, 6))
sns.countplot(x='type', data=df, palette='Set1')
plt.title('Distribution of Netflix Content: Movie vs TV Show')
plt.savefig('/home/ubuntu/mastery_projects/netflix_analysis/content_type.png')

# Top Genres
plt.figure(figsize=(12, 8))
top_genres = df['listed_in'].value_counts().head(10)
sns.barplot(y=top_genres.index, x=top_genres.values, palette='magma')
plt.title('Top 10 Genres on Netflix')
plt.xlabel('Count')
plt.savefig('/home/ubuntu/mastery_projects/netflix_analysis/top_genres.png')

# Content Added Over Years
plt.figure(figsize=(12, 6))
sns.histplot(df['release_year'], bins=25, kde=True, color='red')
plt.title('Content Release Year Distribution')
plt.savefig('/home/ubuntu/mastery_projects/netflix_analysis/release_trend.png')

print("Netflix Project Completed. Files generated.")
