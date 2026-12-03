from pathlib import Path

from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter

file_path = Path(__file__).parent.parent / "DATA" / "sample_machine_learning.pdf"

loader = PyPDFLoader(str(file_path))
documents = loader.load()

text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=200,
    chunk_overlap=10,
)

chunks = text_splitter.split_documents(documents)

for i, t in enumerate(chunks):
    print(f"Chunk {i + 1}:")
    print(t)
    print("-" * 20)