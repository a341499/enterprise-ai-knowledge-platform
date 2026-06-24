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

    # Display the number of documents currently stored.
    print(
        f"Documents Stored : "
        f"{store.get_document_count()}"
    )