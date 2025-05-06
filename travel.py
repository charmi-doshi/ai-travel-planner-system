from crewai import Agent,Task,Crew
from langchain_community.tools import DuckDuckGoSearchRun
from langchain.llms import Ollama

ollama_model = Ollama(model="deepseek-r1:latest")
search_tool = DuckDuckGoSearchRun()

destination = "Tokyo"
duration = 3
interests = 'Food'
budget = "medium"

researcher = Agent(
    role= 'Researcher',
    goal = f"Research new place in {destination}."
    backstory = f"You are helpful AI Research Assistant whose job is to searhc for new places in {destination}",
    verbose = True,
    allow_delegation=False,
    tools=[search_tool],
    llm=ollama_model
) 




