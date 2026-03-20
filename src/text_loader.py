from langchain_community.document_loaders import PyPDFLoader, TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from youtube_transcript_api import YouTubeTranscriptApi
import os


BASE_PATH = r"C:\Users\Deepanjali\Desktop\ai-leadership-insight-agent\data"

#YouTube Transcript
def fetch_youtube_transcript(video_id):
    try:
        api = YouTubeTranscriptApi()
        transcript_list = api.fetch(video_id)

        transcript = " ".join(chunk.text for chunk in transcript_list)

        file_path = os.path.join(BASE_PATH, "earnings_call.txt")

        with open(file_path, "w", encoding="utf-8") as f:
            f.write(transcript)

        print("Transcript saved successfully!")

    except Exception as e:
        print(f"Error: {e}")


#All Documents (PDF + transcript)
def load_documents():
    docs = []

    docs.extend(PyPDFLoader(os.path.join(BASE_PATH, "fact-sheet.pdf")).load())
    docs.extend(PyPDFLoader(os.path.join(BASE_PATH, "investor-presentation.pdf")).load())
    docs.extend(PyPDFLoader(os.path.join(BASE_PATH, "infosys-annual_report-24.pdf")).load())
    docs.extend(PyPDFLoader(os.path.join(BASE_PATH, "q1-fy25-financial-results-auditorsreports.pdf")).load())

    # transcript file
    docs.extend(TextLoader(os.path.join(BASE_PATH, "earnings_call.txt"), encoding="utf-8").load())

    # Split documents
    splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=100)
    return splitter.split_documents(docs)


if __name__ == "__main__":
    video_id = "cPDWCMzaHg4"

    fetch_youtube_transcript(video_id)

    documents = load_documents()

    print(f"Total chunks created: {len(documents)}")
    print(documents[0])