def create_text_feature(df):

    df["text"] = (
        df["name"].astype(str) + " " +
        df["short_description"].astype(str) + " " +
        df["genres"].astype(str) + " " +
        df["tags"].astype(str) + " " + 
        df["detailed_description"].astype(str) + " " +
        df["about_the_game"].astype(str)
    )

    return df


def add_review_score(df):
    """
    создаём рейтинг игры
    на основе отзывов
    """

    df["total_reviews"] = df["positive"] + df["negative"]

    df["review_score"] = df["positive"] / df["total_reviews"]

    df["review_score"] = df["review_score"].fillna(0)

    return df


def filter_popular_games(df):
    """
    убираем игры с маленьким
    количеством отзывов
    """

    df = df[df["total_reviews"] > 500]

    return df