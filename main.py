from src.load_data import load_dataset
from src.preprocessing import (
    create_text_feature,
    add_review_score,
    filter_popular_games
)
from src.embeddings_model import build_embeddings
from src.recommender import recommend_games


def main():

    print("Loading dataset...")

    df = load_dataset("data/steam_games.csv")

    print("Processing dataset...")

    df = create_text_feature(df)

    df = add_review_score(df)

    df = filter_popular_games(df)

    model, embeddings = build_embeddings(df["text"].tolist())

    print("\nRecommendation system ready!")

    while True:

        query = input("\nDescribe the game (or type exit): ")

        if query.lower() == "exit":
            break

        games = recommend_games(
            query,
            model,
            embeddings,
            df
        )

        print("\nRecommended games:")

        for g in games:
            print("-", g)


if __name__ == "__main__":
    main()