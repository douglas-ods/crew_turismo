from crewai.tools import BaseTool
from typing import Type
from pydantic import BaseModel, Field
from langchain_tavily import TavilySearch

class CalculatorToolInput(BaseModel):
    """Input schema for CalculatorTool."""
    operation: str = Field(
        ..., 
        description="A mathematical expression to evaluate, e.g., '200*7' or '5000/2*10'"
    )


class CalculatorTool(BaseTool):
    name: str = "Calculator"
    description: str = (
        "Useful to perform any mathematical calculations, "
        "like sum, minus, multiplication, division, etc. "
        "The input should be a mathematical expression, "
        "for example: '200*7' or '5000/2*10'"
    )
    args_schema: Type[BaseModel] = CalculatorToolInput

    def _run(self, operation: str) -> str:
        """Execute the mathematical calculation."""
        try:
            result = eval(operation)
            return str(result)
        except SyntaxError:
            return "Erro: Sintaxe inválida na expressão matemática"
        except ZeroDivisionError:
            return "Erro: Divisão por zero"
        except Exception as e:
            return f"Erro ao calcular: {str(e)}"


class SearchToolInput(BaseModel):
    """Input schema for SearchTool."""
    query: str = Field(
        ..., 
        description="The search query to find information on the internet"
    )


class WebSearchTool(BaseTool):
    name: str = "Internet Search"
    description: str = (
        "Search the web using Tavily API. "
        "Recommended for finding structured and recent information. "
        "Input should be a search query string."
    )
    args_schema: Type[BaseModel] = SearchToolInput

    def _run(self, query: str) -> str:
        """Execute the web search using Tavily API."""
        try:
            if not query or query.strip() == "":
                return "Erro: A consulta de pesquisa não pode estar vazia"
            
            search_tavily = TavilySearch(max_results=4)
            search_res = search_tavily.invoke(query)
            return str(search_res)
        except Exception as e:
            return f"Erro ao realizar a pesquisa: {str(e)}"
