from app.rag.embedding.embed import embed_docs
from app.rag.chunking.semantic_chunker import doc_chunker

chunks = doc_chunker()
def vector_store_manager():
    embed_docs(chunks)

