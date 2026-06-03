from langchain_community.document_loaders import TextLoader,PyPDFLoader,Docx2txtLoader



def doc_loader():
    faq_file = TextLoader("C:\\Users\\ASUS\\Desktop\\ENTERPRISE_AI_SYSTEM\\docs\\faq.txt")
    refund_file = PyPDFLoader("C:\\Users\\ASUS\\Desktop\\ENTERPRISE_AI_SYSTEM\\docs\\refund_policy.pdf")
    return_file = PyPDFLoader("C:\\Users\\ASUS\\Desktop\\ENTERPRISE_AI_SYSTEM\\docs\\return_policy.pdf")
    shipping_file = Docx2txtLoader("C:\\Users\\ASUS\\Desktop\\ENTERPRISE_AI_SYSTEM\\docs\\shipping_policy.docx")

    documents = []
    for loader in [faq_file, refund_file, return_file, shipping_file]:
        documents.extend(loader.load())
    for doc in documents:

        source = doc.metadata.get("source", "")

        if "refund_policy" in source:
            doc.metadata["document_type"] = "refund_policy"

        elif "return_policy" in source:
            doc.metadata["document_type"] = "return_policy"

        elif "faq" in source:
            doc.metadata["document_type"] = "faq"

        elif "shipping" in source:
            doc.metadata["document_type"] = "shipping_policy"
    return documents
