from dotenv import load_dotenv
load_dotenv()
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate
from langchain_core.runnables import RunnableParallel, RunnablePassthrough, RunnableLambda, RunnableBranch
from langchain_core.output_parsers import StrOutputParser

model = ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite")

prompt1 = PromptTemplate.from_template(
    "Write a detailed report on {topic}."
)

prompt2 = PromptTemplate.from_template(
    "Write a 50-word brief summary on {topic}."
)

parser = StrOutputParser()

report_chain = prompt1 | model | parser
summary_chain = prompt2 | model | parser

branch_chain = RunnableBranch(
    (lambda x: len(x.split()) > 50, summary_chain),
    RunnablePassthrough()
)

chain = report_chain | branch_chain

response = chain.invoke({"topic": "India's economic growth in 2026-2027"})

print("Report:", response)