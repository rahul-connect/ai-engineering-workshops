import os

from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()

EMBEDDING_MODEL = os.environ["EMBEDDING_MODEL"]
EMBEDDING_DIMENSIONS = int(os.environ["EMBEDDING_DIMENSIONS"])

client = genai.Client(
    api_key=os.environ["GOOGLE_API_KEY"],
)

def generate_embeddings(
    texts: list[str],
    task_type: str,
) -> list[list[float]]:

    response = client.models.embed_content(
        model=EMBEDDING_MODEL,
        contents=texts,
        config=types.EmbedContentConfig(
            task_type=task_type,
            output_dimensionality=EMBEDDING_DIMENSIONS,
        ),
    )

    vectors = []

    for embedding in response.embeddings or []:
        if embedding.values is None:
            raise ValueError("Embedding values are missing.")

        vectors.append(embedding.values)

    return vectors



if __name__ == "__main__":
    text = "The installer becomes unresponsive during setup."

    vectors = generate_embeddings(
        texts=[text],
        task_type="RETRIEVAL_DOCUMENT",
    )

    embedding = vectors[0]

    print("Original text:", text)
    print("Embedding dimensions:", len(embedding))
    print("First 10 values:", embedding[:10])
