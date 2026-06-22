# Define a function that splits text into word-aware chunks.
def chunk_text(text, chunk_size=300):

    # Create an empty list to store the final chunks.
    chunks = []

    # Store the total length of the input text.
    text_length = len(text)

    # Start reading from the first character in the text.
    start = 0

    # Continue chunking until the start position reaches the end of the text.
    while start < text_length:

        # Calculate the maximum possible end position for the current chunk.
        end = start + chunk_size

        # If the calculated end goes beyond the text length, use the actual text length.
        if end >= text_length:

            # Extract the final chunk from the current start position to the end of the text.
            chunk = text[start:text_length]

            # Remove leading and trailing whitespace from the final chunk.
            chunk = chunk.strip()

            # Add the final chunk only if it contains text.
            if chunk:

                # Store the cleaned final chunk.
                chunks.append(chunk)

            # Stop the loop because the full text has been processed.
            break

        # Find the last space before the chunk boundary so words are not split.
        split_position = text.rfind(" ", start, end)

        # If no space is found, fall back to the original end position.
        if split_position == -1:

            # Use the calculated end position when no safe word boundary exists.
            split_position = end

        # Extract the chunk from the current start position to the safe split position.
        chunk = text[start:split_position]

        # Remove leading and trailing whitespace from the chunk.
        chunk = chunk.strip()

        # Add the chunk only if it contains text.
        if chunk:

            # Store the cleaned chunk.
            chunks.append(chunk)

        # Move the start position to the character after the split position.
        start = split_position + 1

    # Return the complete list of word-aware chunks.
    return chunks


# Run this test block only when this file is executed directly.
if __name__ == "__main__":

    # Define sample text with repeated words to test word-aware chunking.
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