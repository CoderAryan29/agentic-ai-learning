import os
from dotenv import load_dotenv

from langchain_community.llms import ollama
import streamlit as st
from langchain_core.prompts import ChatPromptTemplate
load_dotenv()
#Langsmith tracking
os.environ["Langchain_api_key"]=os.getenv("Langchain_api_key")
os.environ["LANGCHAIN_TRACING_V2"]=os.getenv("LANGCHAIN_TRACING_V2")
os.environ["LANGCHAIN_PROJECT"]=os.getenv("LANGCHAIN_PROJECT")

