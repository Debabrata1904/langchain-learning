from pathlib import Path
from langchain_community.document_loaders import DirectoryLoader, PyPDFLoader

path = Path(__file__).parent / "Books"

loader = DirectoryLoader(
    path=path,
    glob='*.pdf',
    loader_cls=PyPDFLoader
)

docs = loader.load()

#print(docs)

print("Total Documents:", len(docs))

for i, doc in enumerate(docs):
    print("\nDocument:", i + 1)
    print("Source:", doc.metadata["source"])
    print("Page:", doc.metadata["page"] + 1)
    print("Content:", doc.page_content[:100])