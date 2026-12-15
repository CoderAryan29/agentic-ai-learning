from fastapi import FastAPI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
import os
from langchain_groq import ChatGroq
from dotenv import load_dotenv
load_dotenv()

from langserve import add_routes

groq_api_key=os.getenv("groq_api_key")
model=ChatGroq(model="openai/gpt-oss-120b",groq_api_key=groq_api_key)


'''Create PROMPT TEMPLATE'''
generic_template="Transalte the following data into {language}:"

prompt=ChatPromptTemplate.from_messages(
    [("system",generic_template),("user",'{text}')])

parser=StrOutputParser()


chain=prompt|model|parser

'''APP DEFINATION'''

app=FastAPI (title="Langchain servers",
             version="1.0",
             description="Simple API server"
)

add_routes(
    app,
    chain,
    path="/chain"
)

if __name__=="__main__":
    import uvicorn
    uvicorn.run(app,host="localhost",port=8000)