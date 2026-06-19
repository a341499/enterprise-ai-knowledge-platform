# Import the document loading function so that enterprise
# knowledge documents can be read from disk.
from document_loader import load_document

# Import the document normalization function so that
# formatting issues can be cleaned automatically.
from document_normalizer import normalize_document

# Import the chunking function so that normalized content
# can be split into smaller retrieval-friendly chunks.
from text_chunker import chunk_text


# Execute the following code only when this file is run
# directly from the command line.
if __name__ == "__main__":

    # Define the sample document that will be used to
    # test the complete ingestion workflow.
    sample_file = "data/sample_enterprise_knowledge.md"

    # Display a message indicating that the pipeline test
    # has started.
    print("\nStarting Knowledge Ingestion Pipeline Test\n")

    # Load the document and store the returned metadata
    # and content.
    document = load_document(sample_file)

    # Display the loaded document name.
    print(f"Document Name : {document['file_name']}")

    # Display the total number of characters contained
    # in the document.
    print(f"Character Count : {document['character_count']}")

    # Pass the document content through the normalization
    # layer so that formatting issues are cleaned.
    normalized_content = normalize_document(document["content"])

    # Pass the normalized content into the chunking layer
    # so that retrieval-friendly chunks can be created.
    chunks = chunk_text(normalized_content, chunk_size=150)

    # Display the total number of chunks created.
    print(f"\nTotal Chunks Created : {len(chunks)}")

    # Loop through every generated chunk.
    for index, chunk in enumerate(chunks, start=1):

        # Display the current chunk number.
        print(f"\nChunk {index}")

        # Display a separator line.
        print("-" * 50)

        # Display the current chunk content.
        print(chunk)

        # Display a closing separator line.
        print("-" * 50)