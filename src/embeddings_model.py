from sentence_transformers import SentenceTransformer


def build_embeddings(texts):

    print("Loading embedding model...")

    model = SentenceTransformer("all-MiniLM-L6-v2")

    print("Encoding games...")

    embeddings = model.encode(
        texts,
        show_progress_bar=True
    )

    return model, embeddings