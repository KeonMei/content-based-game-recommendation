import pandas as pd


def load_dataset(path):

    df = pd.read_csv(path)

    columns = [
        "name",
        "short_description",
        "detailed_description",
        "about_the_game",
        "genres",
        "tags",
        "positive",
        "negative"
        
    ]

    df = df[columns]

    df = df.dropna()

    return df