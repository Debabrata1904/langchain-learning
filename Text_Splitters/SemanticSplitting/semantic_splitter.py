from pathlib import Path
from dotenv import load_dotenv

from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_experimental.text_splitter import SemanticChunker

# Load API key
load_dotenv()

# Read text file
path = Path(__file__).parent.parent / "DATA" / "semantic.txt"
text = path.read_text(encoding="utf-8")

# Initialize embedding model
embeddings = GoogleGenerativeAIEmbeddings(
    model="models/gemini-embedding-001"
)

# Initialize Semantic Chunker
text_splitter = SemanticChunker(
    embeddings,
    breakpoint_threshold_type="percentile",
    breakpoint_threshold_amount=85,
    min_chunk_size=100,
)

# Create semantic chunks
documents = text_splitter.create_documents([text])

# Display output
print("Total Chunks:", len(documents))

for i, doc in enumerate(documents):
    print(f"\nChunk {i + 1}:")
    print(doc.page_content)
    print("Metadata:", doc.metadata)
    print("-" * 50)