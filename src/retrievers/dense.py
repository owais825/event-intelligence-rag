from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS




def build_dense_retriever(documents, model_name):
    embeddings = HuggingFaceEmbeddings(model_name=model_name)
    vs = FAISS.from_documents(documents, embeddings)
    return vs.as_retriever(search_kwargs={"k": 5})