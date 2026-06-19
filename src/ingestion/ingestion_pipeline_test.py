# Import the document loading function from the document_loader module
# so that this pipeline can read enterprise knowledge documents
from document_loader import load_document

# Import the chunking function from the text_chunker module
# so that loaded document content can be split into smaller chunks
from text_chunker import chunk_text


# Execute the following code only when this file is run directly
# and not when it is imported by another module
if __name__ == "__main__":

    # Define the location of the sample enterprise knowledge document
    # that will be used to test the ingestion pipeline
    sample_file = "data/sample_enterprise_knowledge.md"

    # Display a message indicating that the pipeline test has started
    print("\nStarting Knowledge Ingestion Pipeline Test\n")

    # Load the document using the document loader module
    # and store the returned metadata and content
    document = load_document(sample_file)

    # Display the name of the loaded document
    print(f"Document Name : {document['file_name']}")

    # Display the number of characters contained in the document
    print(f"Character Count : {document['character_count']}")

    # Pass the document content into the chunking module
    # so that the content can be divided into smaller segments
    chunks = chunk_text(document["content"], chunk_size=150)

    # Display the total number of chunks generated
    print(f"\nTotal Chunks Created : {len(chunks)}")

    # Loop through every generated chunk
    # so that each chunk can be displayed individually
    for index, chunk in enumerate(chunks, start=1):

        # Display the chunk number currently being processed
        print(f"\nChunk {index}")

        # Display a separator line to improve readability
        print("-" * 50)

        # Display the content of the current chunk
        print(chunk)

        # Display another separator line
        print("-" * 50)