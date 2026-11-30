from dotenv import load_dotenv
load_dotenv()
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate
from langchain_core.runnables import RunnableSequence, RunnableParallel
from langchain_core.output_parsers import StrOutputParser

model = ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite")

parser = StrOutputParser()

prompt_template1 = PromptTemplate.from_template(
    "Generate e tweet about {topic}."
)
prompt_template2 = PromptTemplate.from_template(
    "Generate a LinkedIn post about {topic}."
)

#tweet_chain = RunnableSequence(prompt_template1, model1, parser)
tweet_chain = prompt_template1 | model | parser

#linkedin_chain = RunnableSequence(prompt_template2, model2, parser)
linkedin_chain = prompt_template2 | model | parser

# Create a parallel runnable that runs both chains
parallel_chain = RunnableParallel({
    "tweet": tweet_chain,
    "linkedin": linkedin_chain
})

result = parallel_chain.invoke({"topic": "AI"})

print("Tweet: ", result["tweet"])
print("LinkedIn: ", result["linkedin"])