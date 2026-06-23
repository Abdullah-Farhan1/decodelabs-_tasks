catalog = {
    "action":  ["Mad Max", "John Wick", "Die Hard"],
    "comedy":  ["The Hangover", "Superbad", "Step Brothers"],
    "sci-fi":  ["Inception", "Interstellar", "The Matrix"],
    "horror":  ["Get Out", "A Quiet Place", "It"],
    "romance": ["The Notebook", "Titanic", "La La Land"],
}

print("Genres:", ", ".join(catalog.keys()))
genre = input("Enter your preferred genre: ").lower().strip()

if genre in catalog:
    print(f"\nRecommended for you:")
    for movie in catalog[genre]:
        print(f"  - {movie}")
else:
    print("No recommendations found for that genre.")
