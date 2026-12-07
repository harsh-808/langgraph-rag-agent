
import os
from langchain_chroma import Chroma
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter

# Local database directory
CHROMA_DB_DIR = os.path.join(os.path.dirname(__file__), "chroma_db")

# Embedding model
embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

# Initialize local ChromaDB
vectorstore = Chroma(
    collection_name="langgraph_rag",
    embedding_function=embeddings,
    persist_directory=CHROMA_DB_DIR
)


def get_retriever():
    return vectorstore.as_retriever(
        search_kwargs={"k": 5}
    )


def add_document_to_vectorstore(text_content: str):
    if not text_content:
        raise ValueError("Document content cannot be empty.")

    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200,
        add_start_index=True,
    )

    documents = text_splitter.create_documents([text_content])

    print(
        f"Splitting document into {len(documents)} chunks for indexing..."
    )

    vectorstore.add_documents(documents)

    print(
        f"Successfully added {len(documents)} chunks to ChromaDB."
    )

    return len(documents)
