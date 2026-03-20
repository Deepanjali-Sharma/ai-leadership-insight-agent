from langchain_groq import ChatGroq
from dotenv import load_dotenv
import os

load_dotenv()

def generate_answer(query, docs):

    if not docs:
        return "No relevant information found in documents."

    context = ""
    for i, doc in enumerate(docs):
        context += f"\n[Source {i+1}]:\n{doc.page_content}\n"

    context = context[:4000]

    prompt = f"""
    You are an AI assistant for leadership insights.

    Use ONLY the context below to answer.
    If answer is not found, say "Not available in documents."

    Context:
    {context}

    Question:
    {query}

    Answer:
    """

    llm = ChatGroq(
        model=os.getenv("MODEL_NAME"),
        groq_api_key=os.getenv("GROQ_API_KEY")
    )

    response = llm.invoke(prompt)

    return response.content