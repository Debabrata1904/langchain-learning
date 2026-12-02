
from dotenv import load_dotenv
load_dotenv()
from pathlib import Path
from langchain_community.document_loaders import TextLoader
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser

model = ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite")

prompt_template1 = PromptTemplate.from_template(
    "write e summary of {topic}."
)

parser = StrOutputParser()

file_path = Path(__file__).parent / "sample.txt"
loader = TextLoader(file_path, encoding="utf-8")

documents = loader.load()

chain = prompt_template1 | model | parser

result = chain.invoke({"topic": documents[0].page_content})

print(result)