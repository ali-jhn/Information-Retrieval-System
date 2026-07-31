from transformers import AutoTokenizer, AutoModel
import os

# Create models directory
os.makedirs('models', exist_ok=True)
model_path = "models/parsbert"

# First time: Download and save
tokenizer = AutoTokenizer.from_pretrained("HooshvareLab/bert-base-parsbert-uncased")
model = AutoModel.from_pretrained("HooshvareLab/bert-base-parsbert-uncased")

# Save model and tokenizer locally
try:
    tokenizer.save_pretrained(model_path)
    model.save_pretrained(model_path)
    print('Saved successfuly')
except Exception as e:
    print(f"Error saving model and tokenizer: {e}")

