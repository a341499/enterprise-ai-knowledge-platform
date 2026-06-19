# Import the Path class so file paths can be handled consistently
# across Windows, Linux, and macOS
from pathlib import Path


# Define a function that loads a document from disk
def load_document(file_path):

    # Convert the incoming string path into a Path object
    document_path = Path(file_path)

    # Read the document contents using UTF-8 encoding
    content = document_path.read_text(encoding="utf-8")

    # Create a dictionary to store document information
    document = {

        # Store only the file name
        "file_name": document_path.name,

        # Store the full file path
        "file_path": str(document_path),

        # Calculate and store the total character count
        "character_count": len(content),

        # Store the actual document content
        "content": content,
    }

    # Return the document information to the caller
    return document


# Execute the following code only when this file is run directly
if __name__ == "__main__":

    # Define the path to the sample knowledge document
    sample_file = "data/sample_enterprise_knowledge.md"

    # Load the sample document
    document = load_document(sample_file)

    # Print a blank line and success message
    print("\nDocument Loaded Successfully\n")

    # Display the file name
    print(f"File Name       : {document['file_name']}")

    # Display the total character count
    print(f"Character Count : {document['character_count']}")

    # Print a section heading for the preview
    print("\nPreview:\n")

    # Display the first 200 characters of the document
    print(document["content"][:200])