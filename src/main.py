from src.config import GROQ_API_KEY
from src.data_loader import load_data
from src.feature_engg import add_event_text
from src.chunking import chunk_documents
from src.retrievers.dense import build_dense_retriever
from src.retrievers.sparse import build_bm25
from src.retrievers.hybrid import hybrid_retrieve
from src.agent import build_agent


# Load data
df = load_data("data/V_EVENT_DETAILS_202512311554.csv")
df = add_event_text(df)


# Chunking
docs = chunk_documents(df["event_text"].tolist())


# Retrievers
dense = build_dense_retriever(
    docs,
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

bm25 = build_bm25(docs)


retrieval_fn = lambda q: hybrid_retrieve(q, dense, bm25, docs, GROQ_API_KEY)
agent = build_agent(retrieval_fn, GROQ_API_KEY)


# Run
query = "Give me complete details on Event INC020147"
result = agent.invoke({"question": query})
print(result["answer"])