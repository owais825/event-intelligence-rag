from langgraph.graph import StateGraph
from langchain_groq import ChatGroq
from src.prompt import RAG_TEMPLATE
from src.config import LLM_MODEL


class RAGState(dict):
    pass




def build_agent(retrieval_fn, api_key):
    llm = ChatGroq(model=LLM_MODEL, temperature=0, api_key=api_key)


    def retrieve(state):
        state["context"] = "\n\n".join(d.page_content for d in retrieval_fn(state["question"]))
        return state


    def answer(state):
        prompt = RAG_TEMPLATE.format(context=state["context"], question=state["question"])
        state["answer"] = llm.invoke(prompt).content
        return state


    g = StateGraph(RAGState)
    g.add_node("retrieve", retrieve)
    g.add_node("answer", answer)
    g.set_entry_point("retrieve")
    g.add_edge("retrieve", "answer")


    return g.compile()
    g.set_finish_point("answer")