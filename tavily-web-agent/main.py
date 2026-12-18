from dotenv import load_dotenv
from langchain.tools import tool
from langchain.agents import create_agent
from langchain_core.messages import HumanMessage as human_message
from langchain_openai import ChatOpenAI
#from tavily import TavilyClient
from langchain_tavily import TavilySearch

#tavily = TavilyClient()
load_dotenv()


llm = ChatOpenAI(model_name="gpt-6-luna", temperature=1)
tools = [TavilySearch()]
agent = create_agent(llm, tools)

result = agent.invoke(
    {
        "messages": human_message(content="Search for 3 job postings for a AI engineer in Jacksonville Florida."),
    })

print(result)