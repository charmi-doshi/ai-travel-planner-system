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

writer = Agent(
    role= 'Tour Guide',
    goal = f"Create travel itinerary in {destination} for {duration} days trip with focus on {interests} and with a {budget} budget."
    backstory = f"You are an expereince tour guide who writes travel itineraries for people.",
    verbose = True,
    allow_delegation=False,
    llm=ollama_model
) 



