RAG_TEMPLATE = """
    You are an Event Intelligence Assistant.
    Answer ONLY using the context below.
    If the answer is missing, say: Information not available in the dataset.


   CONTEXT:
    {context}


   QUESTION:
   {question}


    ANSWER:
           """