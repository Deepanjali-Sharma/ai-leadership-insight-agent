import os

# LLM (Groq)
MODEL_NAME = "llama3-70b-8192"

# Embeddings (local HuggingFace)
EMBEDDING_MODEL = "all-MiniLM-L6-v2"

# Groq API Key
GROQ_API_KEY = os.getenv("GROQ_API_KEY")