from dotenv import load_dotenv
load_dotenv()
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate
from langchain_core.runnables import RunnableSequence
from langchain_core.output_parsers import StrOutputParser

model = ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite")

# prompt

prompt_template = PromptTemplate.from_template(
    "Write a joke about {topic}."
)

parser = StrOutputParser()

chain = RunnableSequence(prompt_template, model, parser)

response = chain.invoke({"topic": "AI"})

print("Response:", response)