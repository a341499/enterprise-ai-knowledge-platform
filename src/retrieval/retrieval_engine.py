# Import Path so we can build reliable project paths.
from pathlib import Path

# Import sys so we can add project folders to Python's import path.
import sys

# Store the project root directory by moving two levels up from this file.
project_root = Path(__file__).resolve().parents[2]

# Add the embeddings folder to Python's import path.
sys.path.append(str(project_root / "src" / "embeddings"))

# Add the vectorstore folder to Python's import path.
sys.path.append(str(project_root / "src" / "vectorstore"))

# Import the embedding generator so user queries can become vectors.
from embedding_generator import generate_embedding

# Import the ChromaDB store so retrieval can search stored vectors.
from chromadb_store import ChromaDBStore


# Define a retrieval engine class that handles semantic search.
class RetrievalEngine:

    # Initialize the retrieval engine.
    def __init__(self):

        # Create a ChromaDB store object.
        self.store = ChromaDBStore()

    # Search for relevant chunks using a user query.
    def search(self, query, top_k=3):

        # Generate an embedding for the user query.
        query_embedding = generate_embedding(query)

        # Extract the embedding vector from the embedding object.
        query_vector = query_embedding["embedding"]

        # Search the ChromaDB collection using the query vector.
        results = self.store.collection.query(
            query_embeddings=[query_vector],
            n_results=top_k
        )

        # Return the raw ChromaDB search results.
        return results