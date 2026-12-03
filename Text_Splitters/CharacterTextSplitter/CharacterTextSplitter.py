from pathlib import Path
from langchain_text_splitters import CharacterTextSplitter

file_path = Path(__file__).parent.parent / "DATA" / "sample.txt"

text = file_path.read_text(encoding="utf-8")

text_splitter = CharacterTextSplitter(
    separator="\n\n", # "\n", "\n\n", " ", ".", ",", ":", ";" etc.
    chunk_size=500,
    chunk_overlap=50,
)
texts = text_splitter.split_text(text)

for i, t in enumerate(texts):
    print(f"Chunk {i + 1}:")
    print(t)
    print("-" * 20)