# Import the ChromaDB library.
import chromadb


# Define a class that manages ChromaDB operations.
class ChromaDBStore:

    # Initialize the ChromaDB client and collection.
    def __init__(self):

        # Create a persistent ChromaDB client.
        self.client = chromadb.PersistentClient(
            path="data/chromadb"
        )

        # Create or retrieve the enterprise collection.
        self.collection = self.client.get_or_create_collection(
            name="enterprise_knowledge"
        )

    # Return the collection name.
    def get_collection_name(self):

        return self.collection.name

    # Return the number of documents currently
    # stored in the collection.
    def get_document_count(self):

        # Return the collection count.
        return self.collection.count()

    # Store a document, embedding, and metadata
    # inside the ChromaDB collection.
    def add_document(
        self,
        document_id,
        document_text,
        embedding_vector,
        metadata
    ):

        # Add the document to ChromaDB.
        self.collection.add(

            # Unique identifier.
            ids=[document_id],

            # Original text chunk.
            documents=[document_text],

            # Embedding vector.
            embeddings=[embedding_vector],

            # Metadata dictionary.
            metadatas=[metadata]
        )


# Execute only when run directly.
if __name__ == "__main__":

    # Create the ChromaDB store object.
    store = ChromaDBStore()

    # Display a heading for the test output.
    print("\nChromaDB Storage Test\n")

    # Display the active collection name.
    print(
        f"Collection Name : "
        f"{store.get_collection_name()}"
    )

    # Define a sample document identifier.
    sample_document_id = "sample_chunk_001"

    # Define sample document text.
    sample_document_text = (
        "Enterprise AI Knowledge Platform "
        "supports semantic retrieval."
    )

    # Define a small sample embedding vector
    # for storage testing.
    sample_embedding_vector = [0.1, 0.2, 0.3, 0.4]

    # Define metadata that describes the source
    # of the sample document.
    sample_metadata = {
        "source_document": "sample_enterprise_knowledge.md",
        "chunk_number": 1
    }

    # Store the sample document, embedding,
    # and metadata in ChromaDB.
    store.add_document(
        document_id=sample_document_id,
        document_text=sample_document_text,
        embedding_vector=sample_embedding_vector,
        metadata=sample_metadata
    )

    # Display a success message after storage completes.
    print("\nDocument Stored Successfully")

    # Display the number of documents currently
    # stored in the collection.
    print(
        f"Documents Stored : "
        f"{store.get_document_count()}"
    )