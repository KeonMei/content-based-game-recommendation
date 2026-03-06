from sklearn.metrics.pairwise import cosine_similarity
from src.query_processing import normalize_query


def recommend_games(query, model, embeddings, df, top_n=5):
    """
    Recommendation system учитывает:
    - similarity (смысл текста)
    - review_score (качество игры)
    - popularity (количество отзывов)
    - AAA boost (очень популярные игры)
    """

    query_embedding = model.encode([query])

    similarities = cosine_similarity(
        query_embedding,
        embeddings
    )[0]

    df["similarity"] = similarities

    df["popularity"] = df["total_reviews"] / df["total_reviews"].max()

    df["final_score"] = (
        df["similarity"] * 0.75 +
        df["review_score"] * 0.10 +
        df["popularity"] * 0.15
    )

    results = df.sort_values(
        by="final_score",
        ascending=False
    )

    return results["name"].head(top_n).tolist()