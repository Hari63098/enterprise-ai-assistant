from langchain_community.vectorstores import FAISS
from langchain_huggingface import HuggingFaceEmbeddings

embeddings = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")
def doc_retriever():
    vectorstore = FAISS.load_local(
        r"C:\Users\ASUS\Desktop\ENTERPRISE_AI_SYSTEM\app\rag\vectorstore",
        embeddings,
        allow_dangerous_deserialization=True
    )
    retriever = vectorstore.as_retriever(
        search_type="similarity",  # or "mmr" for diversity
        search_kwargs={"k": 3}     # number of results to return
    )
    return retriever
