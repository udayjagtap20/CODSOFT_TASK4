# Content-based filtering: suggest movies whose genres match what you like
MOVIES = {
    "Inception": {"sci-fi", "action", "thriller"},
    "Interstellar": {"sci-fi", "drama", "adventure"},
    "The Dark Knight": {"action", "crime", "thriller"},
    "3 Idiots": {"comedy", "drama"},
    "Dangal": {"sports", "drama"},
    "Lagaan": {"sports", "drama", "adventure"},
    "Hera Pheri": {"comedy", "crime"},
    "Avengers": {"action", "sci-fi", "adventure"},
    "Chak De India": {"sports", "drama"},
    "Drishyam": {"crime", "thriller", "drama"},
}


def recommend(liked, top=3):
    scores = {}
    for name, genres in MOVIES.items():
        # similarity = shared genres / all genres (Jaccard similarity)
        score = len(genres & liked) / len(genres | liked)
        if score > 0:
            scores[name] = score
    return sorted(scores.items(), key=lambda item: item[1], reverse=True)[:top]


def main():
    all_genres = sorted(set().union(*MOVIES.values()))
    print("Genres:", ", ".join(all_genres))
    text = input("Which genres do you like? (comma separated): ")
    liked = {g.strip().lower() for g in text.split(",") if g.strip()}
    results = recommend(liked)
    if not results:
        print("No match found. Pick genres from the list.")
    for name, score in results:
        print(f"{name} ({score:.0%} match)")


if __name__ == "__main__":
    main()
