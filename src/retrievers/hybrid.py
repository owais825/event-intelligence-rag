from retrievers.sparse import bm25_retrieve
from hyde import generate_hypothetical_doc


def hybrid_retrieve(query, dense_retriever, bm25, documents, api_key):
    hypo = generate_hypothetical_doc(query, api_key)
    dense_docs = dense_retriever.invoke(hypo)
    sparse_docs = bm25_retrieve(bm25, documents, query)


    seen = set()
    final = []
    for d in dense_docs + sparse_docs:
        if d.page_content not in seen:
            seen.add(d.page_content)
            final.append(d)
    return final[:6]