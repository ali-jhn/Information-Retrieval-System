import json
from transformers import AutoTokenizer, AutoModel
import torch
from tqdm import tqdm
import os
from similarity import get_embedding


os.makedirs('phase_1_result', exist_ok=True)

# model_path = "parsbert"

tokenizer = AutoTokenizer.from_pretrained("HooshvareLab/bert-base-parsbert-uncased")  
model = AutoModel.from_pretrained("HooshvareLab/bert-base-parsbert-uncased")

with open('IR_bonus_dataset.json', 'r', encoding='utf-8') as file:
    dataset = json.loads(file.read())


for idx, data in dataset.items():
    embedding = get_embedding(data['content'])
    processed_doc = {
        "doc_id": idx,
        "content": data['content'],
        "embedding": embedding
    }
    
    try:
        filename = f'phase_1_result/{idx}.json'
        with open(filename, 'w', encoding='utf-8') as file:
            json.dump(processed_doc, file, ensure_ascii=False, indent=2)
    except Exception as e:
        print(f"Error saving document {idx}: {e}")
        continue

