from dotenv import load_dotenv
load_dotenv()
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate
from langchain_core.runnables import RunnableSequence, RunnableParallel, RunnablePassthrough, RunnableLambda
from langchain_core.output_parsers import StrOutputParser

model = ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite")

# prompt

prompt1 = PromptTemplate.from_template(
    "Write a joke about {topic}."
)

parser = StrOutputParser()

# runable_lambda
def word_count(joke: str) -> int:
    return len(joke.split())

word_count_chain = RunnableLambda(func=word_count)


joke_chain = prompt1 | model | parser


parallel_chain = RunnableParallel({
    "joke": RunnablePassthrough(),
    "word_count": word_count_chain
})

chain = joke_chain | parallel_chain

response = chain.invoke({"topic": "AI"})

print("Joke:", response["joke"])
print("Word Count:", response["word_count"])