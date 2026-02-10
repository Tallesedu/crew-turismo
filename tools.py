from dotenv import load_dotenv
import os
from crewai import LLM
from crewai.tools import tool
from langchain_community.tools import DuckDuckGoSearchResults
#from langchain_tavily import TavilySearch

load_dotenv()

id_model = "gemini/gemini-2.5-flash"

gemini = LLM(
    model = id_model,
    api_key=os.getenv("GOOGLE_API_KEY")
)

class SearchTools:
    @tool("Pesquisa na internet com DuckDuckGo")
    def search_web_tool(query: str):
        """Searches the web and returns results."""
        search_tool = DuckDuckGoSearchResults(num_results=4, verbose=True)
        results = search_tool.run(query)

        return results

    #@tool("Pesquisa na internet com Tavily")
    #def search_tavily(query: str = "") -> str:
        #"""
        #Search the web using Tavily API.
        #Recommended for more structured and recent information.
        #"""
        #search_tavily = TavilySearch(max_results=4)
        #search_res = search_tavily.invoke(query)
        #return search_res

class CalculatorTools:
    @tool("Faça um cálculo")
    def calculate(operation):
        """Useful to perform any mathematical calculations,
        like sum, minus, multiplication, division, etc.
        The input to this tool should be a mathematical
        expression, a couple examples are `200*7` or `5000/2*10`
        """
        try:
            return eval(operation)
        except SyntaxError:
            return "Erro: Sintaxe inválida"