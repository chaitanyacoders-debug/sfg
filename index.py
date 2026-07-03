
from fastapi import FastAPI
import requests as req
from langchain_google_genai import ChatGoogleGenerativeAI
from pydantic import BaseModel
from langchain_tavily import TavilySearch
from langchain.messages import SystemMessage,HumanMessage
from langchain.agents import create_agent
from dotenv import load_dotenv
import os

load_dotenv() 

api_key_gemi = os.getenv("API_KEY")


class Item(BaseModel):
    question:str
    
   


app=FastAPI()



@app.get("/")
def root():
    return {"message": "Hello World"} 




@app.post("/do")
def abc(item : Item):
    model = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    api_key=api_key_gemi,
     )
    tavily_search=TavilySearch(
    tavily_api_key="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",
    max_results=3,
    topic="general",
    )

    search_agent=create_agent(
    model=model,
    tools=[tavily_search],
    system_prompt=SystemMessage(
        """
        you are a search assistant
        for any question related to  current events or events after jan 2025,
        you must use the search tool and answer
        dont rely on internal knowledge


        """)

     )

    res=search_agent.invoke({
    "messages":[HumanMessage(
        item.question
    )]
    })
    return {"message": res["messages"][-1].content[0]["text"]} 


