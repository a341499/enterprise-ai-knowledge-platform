# Define the context assembly component.
class ContextAssembler:

    # Assemble retrieved search results into context.
    def assemble_context(
        self,
        search_results
    ):

        # Extract retrieved documents.
        documents = search_results[
            "documents"
        ][0]

        # Extract metadata.
        metadata = search_results[
            "metadatas"
        ][0]

        # Create empty context list.
        context_parts = []

        # Process each retrieved document.
        for index in range(
            len(documents)
        ):

            # Retrieve document text.
            document_text = documents[
                index
            ]

            # Retrieve metadata.
            document_metadata = metadata[
                index
            ]

            # Format context block.
            context_block = (
                f"Source Document: "
                f"{document_metadata['source_document']}\n"
                f"Chunk Number: "
                f"{document_metadata['chunk_number']}\n"
                f"Content: "
                f"{document_text}\n"
            )

            # Store context block.
            context_parts.append(
                context_block
            )

        # Return assembled context.
        return "\n".join(
            context_parts
        )

# Execute only when run directly.
if __name__ == "__main__":

    # Create context assembler.
    assembler = ContextAssembler()

    # Define sample search results.
    sample_results = {
        "documents": [[
            "Enterprise AI Knowledge Platform supports semantic retrieval."
        ]],
        "metadatas": [[
            {
                "source_document":
                "sample_enterprise_knowledge.md",

                "chunk_number":
                1
            }
        ]]
    }

    # Assemble context.
    context = assembler.assemble_context(
        sample_results
    )

    # Display heading.
    print(
        "\nContext Assembly Test\n"
    )

    # Display assembled context.
    print(context)