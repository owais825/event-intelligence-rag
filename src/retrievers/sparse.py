from rank_bm25 import BM25Okapi
def build_bm25(documents):
    tokenized = [doc.page_content.lower().split() for doc in documents]
    return BM25Okapi(tokenized)


def bm25_retrieve(bm25, documents, query, k=5):
    scores = bm25.get_scores(query.lower().split())
    top_k = sorted(range(len(scores)), key=lambda i: scores[i], reverse=True)[:k]
    return [documents[i] for i in top_k]
