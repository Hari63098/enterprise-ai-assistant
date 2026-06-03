from langchain_text_splitters import RecursiveCharacterTextSplitter
from app.rag.ingestion.document_loader import doc_loader
documents = doc_loader()
def doc_chunker():

    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,      # size of each chunk in characters
        chunk_overlap=50,    # overlap between chunks to preserve context
        length_function=len, # how to measure length (default: len)
        is_separator_regex=False
    )

    # Split documents into chunks
    chunks = text_splitter.split_documents(documents)
    return chunks

