# Import the Ollama library so that Python can communicate
# with the locally running Ollama service.
import ollama


# Define a function that generates a real embedding
# using the nomic-embed-text model.
def generate_embedding(text):

    # Send the text to Ollama and request an embedding.
    response = ollama.embeddings(
        model="nomic-embed-text",
        prompt=text
    )

    # Extract the embedding vector from the response.
    embedding_vector = response["embedding"]

    # Create an embedding object that contains
    # both the source text and generated vector.
    embedding = {

        # Store the original source text.
        "text": text,

        # Store the generated embedding vector.
        "embedding": embedding_vector,
    }

    # Return the embedding object.
    return embedding


if __name__ == "__main__":

    # Define a sample text chunk for testing.
    sample_chunk = "Enterprise AI Knowledge Platform"

    # Generate a real embedding.
    embedding = generate_embedding(sample_chunk)

    # Display a heading.
    print("\nEmbedding Test\n")

    # Display the source text.
    print(f"Text : {embedding['text']}")

    # Display the Python type of the embedding object.
    print(f"Embedding Type : {type(embedding['embedding'])}")

    # Display the vector size.
    print(
        f"Embedding Dimensions : "
        f"{len(embedding['embedding'])}"
    )

    # Verify that a vector was actually generated.
    print(
        f"Vector Generated : "
        f"{len(embedding['embedding']) > 0}"
    )

    # Display first five values.
    print(
        f"First 5 Values : "
        f"{embedding['embedding'][:5]}"
    )

    # Display success message.
    print("\nEmbedding Generation Successful")