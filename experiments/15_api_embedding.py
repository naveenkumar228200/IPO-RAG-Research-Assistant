
import os
import pymupdf
import chromadb

from dotenv import load_dotenv
from google import genai
from google.genai import types


# 1. Load API key
load_dotenv()
api_key = os.getenv("Gemini_API_KEY")

if not api_key:
    raise ValueError("Gemini_API_KEY not found in .env")

client = genai.Client(api_key=api_key)


# 2. Extract text from PDF
pdf_path = "data/raw/swara_baby_drhp.pdf.pdf"

doc = pymupdf.open(pdf_path)

page_number = 45
page = doc[page_number - 1]
text = page.get_text("text")

doc.close()


# 3. Generate embedding using Gemini
response = client.models.embed_content(
    model="gemini-embedding-001",
    contents=text,
    config=types.EmbedContentConfig(
        task_type="RETRIEVAL_DOCUMENT",
        output_dimensionality=768
    )
)

embedding = response.embeddings[0].values

print("Embedding generated successfully!")
print("Embedding dimensions:", len(embedding))


# 4. Initialize ChromaDB
chroma_client = chromadb.PersistentClient(
    path="vectorstore/swara_db"
)

collection = chroma_client.get_or_create_collection(
    name="swara_drhp",
    metadata={"hnsw:space": "cosine"}
)


# 5. Store embedding, document and metadata
document_id = "swara_page_45_chunk1"

collection.add(
    ids=[document_id],
    embeddings=[embedding],
    documents=[text],
    metadatas=[{
        "company": "Swara Baby Products",
        "page": 45,
        "section": "Risk Factors"
    }]
)

print("Embedding stored successfully!")


# 6. Retrieve stored record to verify
result = collection.get(
    ids=[document_id],
    include=["documents", "metadatas"]
)

print("Stored document:", result["documents"])
print("Stored metadata:", result["metadatas"])
print("Total records:", collection.count())
