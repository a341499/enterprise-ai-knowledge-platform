# Import Path utilities.
from pathlib import Path

# Import sys for module path configuration.
import sys

# Determine project root directory.
project_root = Path(__file__).resolve().parents[2]

# Add retrieval module path.
sys.path.append(
    str(project_root / "src" / "retrieval")
)

# Import RAG pipeline.
from rag_pipeline import RAGPipeline

# Import Streamlit.
import streamlit as st

# Configure page title.
st.set_page_config(
    page_title="Enterprise AI Knowledge Platform"
)

# Display application title.
st.title(
    "Enterprise AI Knowledge Platform"
)

# Display application description.
st.write(
    "Ask questions about enterprise knowledge."
)

# Create question input box.
question = st.text_input(
    "Enter your question:"
)

if st.button("Ask"):

    # Verify question was entered.
    if question:

        # Create the RAG pipeline object.
        rag_pipeline = RAGPipeline()

        # Generate grounded answer.
        answer = rag_pipeline.ask(
            question
        )

        # Display grounded answer.
        st.success(
            answer
        )

    else:

        # Prompt user to enter a question.
        st.warning(
            "Please enter a question."
        )