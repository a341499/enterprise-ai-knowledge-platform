# Define a function that cleans raw document content before
# it is sent to the chunking and embedding layers.
def normalize_document(text):

    # Store the incoming text in a working variable so that
    # the original text remains unchanged.
    normalized_text = text

    # Replace escaped markdown heading markers so that
    # "\#" becomes "#".
    normalized_text = normalized_text.replace("\\#", "#")

    # Replace escaped markdown bullet markers so that
    # "\*" becomes "*".
    normalized_text = normalized_text.replace("\\*", "*")

    # Replace Windows carriage-return characters with nothing
    # so line endings become more consistent.
    normalized_text = normalized_text.replace("\r", "")

    # Repeatedly collapse triple blank lines into double blank
    # lines to reduce excessive spacing.
    normalized_text = normalized_text.replace("\n\n\n", "\n\n")

    # Return the cleaned document content to the caller.
    return normalized_text


# Execute the following test code only when this file is
# run directly from the command line.
if __name__ == "__main__":

    # Create a sample string that contains escaped markdown
    # characters similar to those discovered in our sample file.
    sample_text = "\\# Heading\n\n\\* Bullet Item"

    # Pass the sample text through the normalization function.
    cleaned_text = normalize_document(sample_text)

    # Display a heading indicating the original content.
    print("Original Text:")

    # Display the original unmodified sample text.
    print(sample_text)

    # Display a heading indicating the normalized content.
    print("\nNormalized Text:")

    # Display the cleaned text returned by the normalizer.
    print(cleaned_text)