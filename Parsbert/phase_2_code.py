import json
import time
import os
from heapq import nlargest
from similarity import get_embedding, cosine_similarity

def search_similar_documents(query, k=5):
    query_embedding = get_embedding(query)
    
    results = []
    
    results_dir = "phase_1_results"
    for filename in os.listdir(results_dir):
        if filename.endswith('.json'):
            file_path = os.path.join(results_dir, filename)
            with open(file_path, 'r', encoding='utf-8') as f:
                doc_data = json.load(f)
                
                # Calculate similarity with the stored embedding
                similarity = cosine_similarity(query_embedding, doc_data['embedding'])
                results.append((similarity, doc_data['content'], doc_data['doc_id']))
    
    # Get top k results
    top_k = nlargest(k, results, key=lambda x: x[0])
    
    return top_k

query = input("Enter your query: ")  
time1 = time.time()

k = 5  # k is the number of similar documents to retrieve

similar_docs = search_similar_documents(query, k)

print(f"\nTop {k} similar documents for query: {query}\n")
for score, content, doc_id in similar_docs:
    print(f"Document ID: {doc_id}")
    print(f"Content: {content}")
    print(f"Similarity Score: {score:.4f}")
    print("-" * 80)
time2 = time.time()


print("Elapsed Time: ", time2 - time1)
