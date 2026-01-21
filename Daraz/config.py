import os
from dotenv import load_dotenv
from transformers import AutoModelForCausalLM, AutoTokenizer
import torch

load_dotenv()

print(os.getenv("HUGGINGFACEHUB_API_TOKEN"))

class Config:
    ASTRA_DB_API_ENDPOINT = os.getenv("ASTRA_DB_API_ENDPOINT")
    GROQ_API_KEY = os.getenv("GROQ_API_KEY")
    ASTRA_DB_APPLICATION_TOKEN = os.getenv("ASTRA_DB_APPLICATION_TOKEN")
    ASTRA_DB_KEYSPACE = os.getenv("ASTRA_DB_KEYSPACE")
    EMBIDDING_MODEL = "Tower-Babel/Babel-9B-Chat"
    RAG_MODEL = "llama-3.1-8b-instant"


    @staticmethod
    def get_embedding_model():
        model_name = Config.EMBEDDING_MODEL
        device = "cuda" if torch.cuda.is_available() else "cpu"
        
        tokenizer = AutoTokenizer.from_pretrained(model_name)
        model = AutoModelForCausalLM.from_pretrained(
            model_name,
            torch_dtype=torch.bfloat16,
            device_map="auto" if device == "cuda" else None,
            trust_remote_code=True
        )
        model.eval()
        
        return {
            "model": model,
            "tokenizer": tokenizer,
            "device": device
        }