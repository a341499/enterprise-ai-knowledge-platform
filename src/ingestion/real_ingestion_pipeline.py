# Import Path utilities.
from pathlib import Path

# Import sys so project modules can be imported.
import sys

# Determine the project root directory.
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


# Define the real ingestion pipeline.
class RealIngestionPipeline:

    # Initialize pipeline components.
    def __init__(self):

        # Create ChromaDB storage object.
        self.store = ChromaDBStore()

    # Process a chunk and store it.
    def ingest_chunk(
        self,
        chunk_id,
        chunk_text,
        metadata
    ):

        # Generate embedding.
        embedding = generate_embedding(
            chunk_text
        )

        # Extract embedding vector.
        embedding_vector = embedding[
            "embedding"
        ]

        # Store chunk in ChromaDB.
        self.store.add_document(
            document_id=chunk_id,
            document_text=chunk_text,
            embedding_vector=embedding_vector,
            metadata=metadata
        )

# Execute only when run directly.
if __name__ == "__main__":

    # Create ingestion pipeline.
    pipeline = RealIngestionPipeline()

    # Define sample chunk identifier.
    sample_chunk_id = "chunk_001"

    # Define sample chunk text.
    sample_chunk_text = (
        "Enterprise AI Knowledge Platform "
        "supports semantic retrieval."
    )

    # Define sample metadata.
    sample_metadata = {
        "source_document": "sample_enterprise_knowledge.md",
        "chunk_number": 1
    }

    # Ingest the sample chunk.
    pipeline.ingest_chunk(
        chunk_id=sample_chunk_id,
        chunk_text=sample_chunk_text,
        metadata=sample_metadata
    )

    # Display success message.
    print(
        "\nReal Ingestion Successful"
    )