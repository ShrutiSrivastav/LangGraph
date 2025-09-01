from dotenv import load_dotenv
from langchain_core.tools import tool
from langchain_openai import AzureChatOpenAI
from langchain_tavily import TavilySearch
import os

load_dotenv()

@tool
def triple(num:float) -> float:
    """
    param num: a number to triple
    returns: the triple of the input number
    """
    return float(num) * 3

tools = [TavilySearch(max_results=1,verify=False), triple]

llm = AzureChatOpenAI(
        azure_deployment="gpt-4o-mini",
        api_key=os.environ.get("OPENAI_API_KEY"),
        azure_endpoint="https://ai-learning-shruti.openai.azure.com/",
        api_version="2024-12-01-preview",
        model="gpt-4o-mini"
    ).bind_tools(tools)