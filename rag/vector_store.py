import faiss
def build(vectors):
 index=faiss.IndexFlatIP(vectors.shape[1]);index.add(vectors);return index
