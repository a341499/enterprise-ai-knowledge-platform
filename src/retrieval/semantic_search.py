# Import Path utilities.
from pathlib import Path

# Import sys so project modules can be imported.
import sys

# Determine project root directory.
project_root = Path(__file__).resolve().parents[2]

# Add embeddings module path.
sys.path.append(
    str(project_root / "src" / "embeddings")
)

# Add vectorstore module path.
sys.path.append(
    str(project_root / "src" / "vectorstore")
)

# Import embedding generator.
from embedding_generator import generate_embedding

# Import ChromaDB storage layer.
from chromadb_store import ChromaDBStore


# Define semantic search engine.
class SemanticSearch:

    # Initialize search engine.
    def __init__(self):

        # Create ChromaDB store object.
        self.store = ChromaDBStore()

    # Search for similar chunks.
    def search(
        self,
        query_text,
        top_k=3
    ):

        # Generate query embedding.
        query_embedding = generate_embedding(
            query_text
        )

        # Extract vector.
        query_vector = query_embedding[
            "embedding"
        ]

        # Execute ChromaDB search.
        results = self.store.collection.query(
            query_embeddings=[
                query_vector
            ],
            n_results=top_k
        )

        # Return results.
        return results

# Execute only when run directly.
if __name__ == "__main__":

    # Create semantic search object.
    search_engine = SemanticSearch()

    # Define test query.
    test_query = (
        "What supports semantic retrieval?"
    )

    # Execute semantic search.
    results = search_engine.search(
        query_text=test_query,
        top_k=1
    )

    # Display heading.
    print("\nSemantic Search Test\n")

    # Display query.
    print(
        f"Query : {test_query}"
    )

    # Display raw results.
    print(
        f"Results : {results}"
    )