from langchain_text_splitters import RecursiveCharacterTextSplitter

def chunk_documents(texts):
    splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=80)
    return splitter.create_documents(texts)