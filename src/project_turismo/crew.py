from crewai import Agent, Crew, Process, Task
from crewai.project import CrewBase, agent, crew, task
from crewai.agents.agent_builder.base_agent import BaseAgent
from typing import List
from dotenv import load_dotenv 
from project_turismo.tools.custom_tool import CalculatorTool, WebSearchTool


_ = load_dotenv()

web_search_tool = WebSearchTool()
calculator_tool = CalculatorTool()


@CrewBase
class ProjectTurismo():
    """ProjectTurismo crew"""

    agents: List[BaseAgent]
    tasks: List[Task]

 
    @agent
    def agente_pesquisa_destinos(self) -> Agent:
        return Agent(
            config=self.agents_config['agente_pesquisa_destinos'],
            tools=[web_search_tool], # type: ignore[index]
            verbose=True
        )

    @agent
    def agente_expert_logistica(self) -> Agent:
        return Agent(
            config=self.agents_config['agente_expert_logistica'],# type: ignore[index]
            tools=[web_search_tool,calculator_tool],                        
            verbose=True
        )

    @agent
    def agente_planejador_itenerario(self) -> Agent:
        return Agent(
            config=self.agents_config['agente_planejador_itenerario'], # type: ignore[index]
            tools=[web_search_tool],
            verbose=True
        )
  
       
    @task
    def pesquisa_destinos(self) -> Task:
        return Task(
            config=self.tasks_config['pesquisa_destinos'], # type: ignore[index]            
        )

    @task
    def planeja_logistica(self) -> Task:
        return Task(
            config=self.tasks_config['planeja_logistica'], # type: ignore[index]            
            context=[self.pesquisa_destinos()]
        )
    
    @task
    def planeja_itinenario(self) -> Task:
        return Task(
            config=self.tasks_config['planeja_itinenario'], # type: ignore[index]                       
            context=[self.pesquisa_destinos(), self.planeja_logistica()]

        )
        

    @crew
    def crew(self) -> Crew:
        """Creates the CreateCrew crew"""
        # To learn how to add knowledge sources to your crew, check out the documentation:
        # https://docs.crewai.com/concepts/knowledge#what-is-knowledge

        return Crew(
            agents=self.agents, # Automatically created by the @agent decorator
            tasks=self.tasks, # Automatically created by the @task decorator
            process=Process.sequential,
            verbose=True,
            # process=Process.hierarchical, # In case you wanna use that instead https://docs.crewai.com/how-to/Hierarchical/
        )
