
from sentence_transformers import SentenceTransformer


# Step 1: Load the pre-trained embedding model
model = SentenceTransformer("all-MiniLM-L6-v2")


# Step 2: Create a function to generate embeddings
def generate_embedding(text):

    # Convert text into a numerical vector
    embedding = model.encode(text)

    # Return the embedding
    return embedding.tolist()


# Step 3: Test the model
if __name__ == "__main__":

    sample_text = """
    I have experience in Python, SQL,
    Pandas and Machine Learning.
    """

    vector = generate_embedding(sample_text)

    print("Generated Embedding:")
    print(vector)

    print("\nNumber of dimensions:")
    print(len(vector))
