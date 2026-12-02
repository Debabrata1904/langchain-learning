from pathlib import Path
from langchain_community.document_loaders import PyPDFLoader

path = Path(__file__).parent / "Books" / "sample_ai_intro.pdf"

loader = PyPDFLoader(path)
docs = loader.load()
print(docs[0].page_content)
print(docs[0].metadata)
print(len(docs))