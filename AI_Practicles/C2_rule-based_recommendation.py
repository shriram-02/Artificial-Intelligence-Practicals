
# C2: Rule-Based Movie Recommendation System

# Movie Database
movies = [
    {"name": "Avengers Endgame", "genre": "action", "mood": "excited"},
    {"name": "John Wick", "genre": "action", "mood": "excited"},
    {"name": "The Notebook", "genre": "romance", "mood": "happy"},
    {"name": "Titanic", "genre": "romance", "mood": "sad"},
    {"name": "Interstellar", "genre": "sci-fi", "mood": "curious"},
    {"name": "Inception", "genre": "sci-fi", "mood": "excited"},
    {"name": "The Conjuring", "genre": "horror", "mood": "scared"},
    {"name": "Annabelle", "genre": "horror", "mood": "scared"},
    {"name": "3 Idiots", "genre": "comedy", "mood": "happy"},
    {"name": "The Hangover", "genre": "comedy", "mood": "happy"}
]


# Recommendation Function
def recommend_movies(genre, mood):

    recommendations = []

    for movie in movies:

        if movie["genre"] == genre and movie["mood"] == mood:
            recommendations.append(movie["name"])

    return recommendations


# Main Program
print("======================================")
print("     MOVIE RECOMMENDATION SYSTEM")
print("======================================")

print("\nAvailable Genres:")
print("Action, Romance, Sci-Fi, Horror, Comedy")

print("\nAvailable Moods:")
print("Excited, Happy, Sad, Curious, Scared")

# Get user preferences
genre = input("\nEnter your preferred genre: ").lower().strip()

mood = input("Enter your current mood: ").lower().strip()

# Generate recommendations
result = recommend_movies(genre, mood)

# Display recommendations
print("\n--- Movie Recommendations ---")

if result:
    for i, movie in enumerate(result, start=1):
        print(i, ".", movie)
else:
    print("Sorry! No matching movies found.")
    print("Try another genre or mood.")

print("\nRecommendation System Executed Successfully!")
