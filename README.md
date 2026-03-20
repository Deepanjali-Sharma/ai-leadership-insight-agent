# AI Leadership Insight Agent #

This project is a Retrieval-Augmented Generation (RAG) system that analyzes company documents and earnings call transcripts to answer leadership-related questions.

# Features
- PDF document ingestion
- YouTube transcript extraction
- Embedding using HuggingFace
- FAISS vector database
- Retrieval-based QA
- Groq LLM for answer generation

# Setup
git clone https://github.com/Deepanjali-Sharma/ai-leadership-insight-agent
cd ai-leadership-insight-agent
pip install -r requirements.txt

# Add API Key
Create a `.env` file in the root folder:
    MODEL_NAME=llm_model_names
    GROQ_API_KEY=your_api_key_here

# Run
python src/main.py

# Example Questions
- Which segment is performing well?
- what is structured approach to creating investor value?
- What is revenue trend?

# Tech Stack
- LangChain
- FAISS
- HuggingFace
- Groq LLM