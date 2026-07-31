import numpy as np
import json
from transformers import AutoTokenizer, AutoModel
import torch
import numpy as np



tokenizer = AutoTokenizer.from_pretrained("HooshvareLab/bert-base-parsbert-uncased")  
model = AutoModel.from_pretrained("HooshvareLab/bert-base-parsbert-uncased")

def get_embedding(text):
    
    inputs = tokenizer(text, return_tensors="pt", padding=True, truncation=True, max_length=512)
    with torch.no_grad():
        outputs = model(**inputs)
    embedding = outputs.last_hidden_state[:, 0, :].squeeze().tolist()
    return embedding

def cosine_similarity(a, b):
    return np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b))

# Example 
sentences = [
    "هنگام بارش باران، گل‌های باغ دوباره جان می‌گیرند و جلوه‌ای نو پیدا می‌کنند.",
    "با فرو ریختن قطرات آسمانی، بوته‌های گل در گلستان حیاتی تازه می‌یابند و زیبایی‌شان دوچندان می‌شود.",
    "در روزهای بارانی، باغبان با چکمه‌های کهنه در میان همان گل‌ها قدم می‌زند و برای فروش دسته‌گل‌های تازه به شهر می‌رود."
]

# Get embeddings for all sentences
embeddings = [get_embedding(sent) for sent in sentences]

# Calculate similarities between pairs
for i in range(len(sentences)):
    for j in range(i+1, len(sentences)):
        similarity = cosine_similarity(embeddings[i], embeddings[j])
        print(f"Similarity between '{sentences[i]}' and '{sentences[j]}': {similarity:.4f}")