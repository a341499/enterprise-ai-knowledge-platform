# Import Path utilities.
from pathlib import Path

# Import sys for module path management.
import sys

# Determine project root directory.
project_root = Path(__file__).resolve().parents[2]

# Add retrieval module path.
sys.path.append(
    str(project_root / "src" / "retrieval")
)

# Add llm module path.
sys.path.append(
    str(project_root / "src" / "llm")
)

# Import semantic search engine.
from semantic_search import SemanticSearch

# Import context assembler.
from context_assembler import ContextAssembler

# Import grounded response generator.
from grounded_response_generator import (
    GroundedResponseGenerator
)


# Define end-to-end RAG pipeline.
class RAGPipeline:

    # Initialize pipeline components.
    def __init__(self):

        # Create semantic search engine.
        self.search_engine = SemanticSearch()

        # Create context assembler.
        self.context_assembler = (
            ContextAssembler()
        )

        # Create response generator.
        self.response_generator = (
            GroundedResponseGenerator()
        )

    # Execute complete RAG workflow.
    def ask(
        self,
        question
    ):

        # Retrieve relevant knowledge.
        search_results = (
            self.search_engine.search(
                query_text=question,
                top_k=1
            )
        )

        # Assemble retrieved context.
        context = (
            self.context_assembler
            .assemble_context(
                search_results
            )
        )

        # Generate grounded answer.
        answer = (
            self.response_generator
            .generate_response(
                context=context,
                question=question
            )
        )

        # Return answer.
        return answer

# Execute only when run directly.
if __name__ == "__main__":

    # Create RAG pipeline.
    rag_pipeline = RAGPipeline()

    # Define test question.
    test_question = (
        "What does the Enterprise AI Knowledge Platform support?"
    )

    # Execute end-to-end RAG workflow.
    answer = rag_pipeline.ask(
        test_question
    )

    # Display heading.
    print("\nEnd-to-End RAG Test\n")

    # Display question.
    print(
        f"Question : {test_question}"
    )

    # Display answer.
    print(
        f"Answer : {answer}"
    )