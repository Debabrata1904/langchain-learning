
from dotenv import load_dotenv
load_dotenv()
from pathlib import Path
from langchain_community.document_loaders import WebBaseLoader
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser

model = ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite")
'''
prompt_template1 = PromptTemplate.from_template(
    "write e summary of {page}."
)'''

prompt_template2 = PromptTemplate.from_template(
    """
    Answer the question based only on the
    following product information.

    If the answer is not available, say
    "Information not available".

    Product Information:
    {page}

    Question:
    {question}
    """
)

parser = StrOutputParser()

url = "https://www.flipkart.com/ai-nova-2-power-5g-deep-purple-128-gb/p/itmb7aedf4e0e42b?pid=MOBHQZVXP4CQQ38H&lid=LSTMOBHQZVXP4CQQ38HTFJKMM&marketplace=FLIPKART&store=tyy%2F4io&spotlightTagId=default_TrendingId_tyy%2F4io&srno=b_1_15&otracker=browse&fm=organic&iid=a01ee59b-57f3-485f-9894-43aa522fb18a.MOBHQZVXP4CQQ38H.SEARCH&ppt=browse&ppn=browse&ssid=hb3b0nxkts0000001796108755308&ov_redirect=true"
loader = WebBaseLoader(url)

docs = loader.load()

chain = prompt_template2 | model | parser

result = chain.invoke({"page": docs[0].page_content, "question": "What is the price of this product?"})

print(result)

