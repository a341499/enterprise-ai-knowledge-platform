# Import the Ollama Python client.
import ollama


# Define the grounded response generator.
class GroundedResponseGenerator:

    # Generate a grounded answer.
    def generate_response(
        self,
        context,
        question
    ):

        # Build the prompt.
        prompt = (
            "Context:\n"
            f"{context}\n\n"
            "Question:\n"
            f"{question}\n\n"
            "Answer using only the provided context."
        )

        # Send prompt to Ollama.
        response = ollama.chat(
            model="llama3.2:1b",
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ]
        )

        # Return generated answer.
        return response[
            "message"
        ][
            "content"
        ]

# Execute only when run directly.
if __name__ == "__main__":

    # Create grounded response generator.
    generator = GroundedResponseGenerator()

    # Define sample retrieved context.
    sample_context = (
        "Source Document: sample_enterprise_knowledge.md\n"
        "Chunk Number: 1\n"
        "Content: Enterprise AI Knowledge Platform "
        "supports semantic retrieval."
    )

    # Define sample user question.
    sample_question = (
        "What does the Enterprise AI Knowledge Platform support?"
    )

    # Generate grounded response.
    answer = generator.generate_response(
        context=sample_context,
        question=sample_question
    )

    # Display heading.
    print("\nGrounded Response Test\n")

    # Display question.
    print(
        f"Question : {sample_question}"
    )

    # Display answer.
    print(
        f"Answer : {answer}"
    )