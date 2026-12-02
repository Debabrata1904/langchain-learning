from pathlib import Path
from langchain_community.document_loaders import CSVLoader

path = Path(__file__).parent / "Books" / "COMPANY.csv"

loader = CSVLoader(file_path=str(path), encoding="utf-8")
docs = loader.load()

for i, doc in enumerate(docs):
    print("\nDocument:", i + 1)
    print("Source:", doc.metadata["source"])
    print("Content:", doc.page_content[:100])