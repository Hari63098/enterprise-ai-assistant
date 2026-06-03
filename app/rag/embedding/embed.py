from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS

embeddings = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")

def embed_docs(chunks):
    vectorstore = FAISS.from_documents(chunks,embeddings)
    vectorstore.save_local(r"C:\\Users\\ASUS\\Desktop\\ENTERPRISE_AI_SYSTEM\\app\\rag\\vectorstore")
    return vectorstore