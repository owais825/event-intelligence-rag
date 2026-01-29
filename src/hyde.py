from langchain_groq import ChatGroq
from config import LLM_MODEL
import prompt

def generate_hypothetical_doc(query, api_key):
    llm = ChatGroq(model=LLM_MODEL, temperature=0, api_key=api_key)
    prompt = f"""
     Write a hypothetical incident analysis that would answer the question below:


     Question: {query}
     """
    return llm.invoke(prompt).content