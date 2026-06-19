# Define a function that splits document text into smaller fixed-size chunks.
def chunk_text(text, chunk_size=300):

    # Create an empty list that will store all generated chunks.
    chunks = []

    # Start reading the text from the first character.
    start = 0

    # Continue creating chunks until the start position reaches the end of the text.
    while start < len(text):

        # Calculate where the current chunk should end.
        end = start + chunk_size

        # Extract the current chunk from the full text.
        chunk = text[start:end]

        # Add the current chunk to the list of chunks.
        chunks.append(chunk)

        # Move the start position forward to the next chunk.
        start = end

    # Return the complete list of generated chunks.
    return chunks


# Run this test block only when this file is executed directly.
if __name__ == "__main__":

    # Define sample text so the chunking module can be tested independently.
    sample_text = "AIGA1 Enterprise AI Knowledge Platform " * 20

    # Split the sample text into chunks of 100 characters each.
    chunks = chunk_text(sample_text, chunk_size=100)

    # Print the total number of chunks generated.
    print(f"Total Chunks Created: {len(chunks)}")

    # Loop through every generated chunk with its position number.
    for index, chunk in enumerate(chunks, start=1):

        # Print the current chunk number.
        print(f"\nChunk {index}:")

        # Print the current chunk content.
        print(chunk)