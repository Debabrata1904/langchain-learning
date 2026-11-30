from dotenv import load_dotenv
load_dotenv()
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate
from langchain_core.runnables import RunnableSequence, RunnableParallel, RunnablePassthrough
from langchain_core.output_parsers import StrOutputParser

model = ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite")

# prompt

prompt1 = PromptTemplate.from_template(
    "Write a joke about {topic}."
)

prompt2 = PromptTemplate.from_template(
    "Explain the following joke - {joke}."
)

parser = StrOutputParser()

joke_chain = prompt1 | model | parser
explanation_chain = prompt2 | model | parser

parallel_chain = RunnableParallel({
    "joke": RunnablePassthrough(),
    "explanation": explanation_chain
})

chain = joke_chain | parallel_chain

response = chain.invoke({"topic": "AI"})

print("Joke:", response["joke"])
print("Explanation:", response["explanation"])