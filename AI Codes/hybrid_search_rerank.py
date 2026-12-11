# Hybrid Search (Dense Vector + Sparse BM25) combined with Reciprocal Rank Fusion (RRF).
# Why? Dense vectors capture semantic meaning ("car" ~ "automobile"),
# while BM25 captures exact keywords (error codes, product IDs like "ERR_404").
# RRF merges both ranked lists into one better ranking without needing score normalization.

def reciprocal_rank_fusion(ranked_lists: list[list[str]], k: int = 60) -> list[tuple[str, float]]:
    # Formula: RRF_score(doc) = sum(1 / (k + rank)) across all retrievers.
    scores: dict[str, float] = {}

    for results in ranked_lists:
        for rank, doc_id in enumerate(results, start=1):
            scores[doc_id] = scores.get(doc_id, 0.0) + 1.0 / (k + rank)

    # Sort documents by highest combined RRF score first.
    return sorted(scores.items(), key=lambda x: x[1], reverse=True)


# Example: Top docs from Dense Vector Search (FAISS) vs Sparse Keyword Search (BM25)
dense_results = ["doc_A", "doc_B", "doc_C"]
bm25_results = ["doc_C", "doc_D", "doc_A"]

fused = reciprocal_rank_fusion([dense_results, bm25_results])
print("Hybrid RRF Ranking:", fused)
# doc_A and doc_C rank highest because they appeared in BOTH retrievers!
