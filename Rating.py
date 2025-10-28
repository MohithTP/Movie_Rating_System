import pandas as pd

file_path = 'Survey.xlsx'
data = pd.ExcelFile(file_path)

df = data.parse(0)

df.columns.tolist()

columns_of_interest = [
    "Your age",
    'Preferred Language(s) for Movies',
 'How often do you watch movies?',
 'Where do you usually watch movies?',
 'What genre do you enjoy the most?',
 'Name a movie you think is widely popular but overrated. Why?',
 'In your opinion, what makes a movie successful? >> Box Office Revenue',
 'In your opinion, what makes a movie successful? >> Awards and Recognition',
 'In your opinion, what makes a movie successful? >> Audience Reviews',
 'In your opinion, what makes a movie successful? >> Storyline and Direction\xa0',
 'In your opinion, what makes a movie successful? >> Acting and Performance',
 'In your opinion, what makes a movie successful? >> Cultural and Social impact',
 'Which do you value when judging a movie?',
 'Do you feel regional movies represent your culture effectively?',
 'What changes would you like to see in the way movies are promoted in India?',
 'Do you think India produces enough movies that appeal to a global audience?']



df_filtered = df[columns_of_interest]

importance_columns = [
    'In your opinion, what makes a movie successful? >> Box Office Revenue',
    'In your opinion, what makes a movie successful? >> Acting and Performance',
    'In your opinion, what makes a movie successful? >> Awards and Recognition',
    'Do you feel regional movies represent your culture effectively?',
    'In your opinion, what makes a movie successful? >> Storyline and Direction\xa0',
    'In your opinion, what makes a movie successful? >> Audience Reviews',
]

mean_scores = df_filtered[importance_columns].mean()

print(mean_scores)
weights = mean_scores / mean_scores.sum()
print("\nWeights for Each Parameter:")
print(weights)

# Add a column for composite score
df['Composite Score'] = (df[importance_columns] * weights).sum(axis=1)
print("\nSample Composite Scores:")
print(df[['Composite Score']].head())


def classify_movie(score):
    if score >= 4:
        return "Blockbuster"
    elif score >= 3:
        return "Hit"
    elif score >= 2:
        return "Average"
    else:
        return "Flop"

df['Category'] = df['Composite Score'].apply(classify_movie)
print("\nMovie Categories:")
print(df[['Composite Score', 'Category']].head())

df.to_csv("rated_movies.csv", index=False)
