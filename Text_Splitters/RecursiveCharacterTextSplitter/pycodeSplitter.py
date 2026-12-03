from pathlib import Path
from langchain_text_splitters import RecursiveCharacterTextSplitter, Language

path = Path(__file__).parent.parent / "DATA" / "sample.py"

code = path.read_text(encoding="utf-8")

text_splitter = RecursiveCharacterTextSplitter.from_language(
    language=Language.PYTHON,
    chunk_size=150,
    chunk_overlap=0
)

chunks = text_splitter.split_text(code)

for i, t in enumerate(chunks):
    print(f"Chunk {i + 1}:")
    print(t)
    print("-" * 20)