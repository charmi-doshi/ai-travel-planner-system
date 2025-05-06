from crewai import Agent,Task,Crew
from langchain_community.tools import DuckDuckGoSearchRun
from langchain.llms import Ollama

ollama_model = Ollama(model="deepseek-r1:latest")
search_tool = DuckDuckGoSearchRun()

destination = "Tokyo"
duration = 3
interests = 'Food'
budget = "medium"



