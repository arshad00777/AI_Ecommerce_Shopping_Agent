def retrieve(query, products):
    from rag.embeddings import vectorizer
    from rag.vector_store import build
    import faiss
    import numpy as np
    if not products: return []
    v=vectorizer()
    a=v.transform([p['name']+' '+p['category']+' '+p['description'] for p in products]).toarray().astype('float32')
    index=build(a)
    _,ids=index.search(v.transform([query]).toarray().astype('float32'),len(products))
    return [products[i] for i in ids[0] if i>=0]

