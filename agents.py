from crewai import Agent, LLM
from textwrap import dedent
from langchain_community.llms import ollama
from dotenv import load_dotenv
from tools.search_tool import SearchTool as SerperDevAPIWrapper
from tools.calculator_tool import CalculatorTool
load_dotenv()


class TravelAgents:
    def __init__(self):
        self.local_llm = LLM(
            model="ollama/phi3",  # Specify the provider
            base_url="http://localhost:11434"  # Default Ollama URL
        )
        # Use CrewAI's built-in tools
        self.search_tool = SerperDevAPIWrapper()
        self.calculator_tool = CalculatorTool()

    def expert_travel_agent(self):
        return Agent(
            role="Expert Travel Agent",
            backstory=dedent("""Expert in travel planning, logistics and managing.
                I have decades of experience making travel itineraries."""),
            goal=dedent("""Create a 7-day travel itinerary with detailed per-day plans,
                including budget, packing suggestions, local rules and safety tips."""),
            tools=[self.search_tool, self.calculator_tool],
            allow_delegation=False,
            verbose=True,
            llm=self.local_llm,
        )

    def city_selection_expert(self):
        return Agent(
            role="City Selection Expert",
            backstory=dedent("""Expert at analyzing travel data based on various factors and picking out
                the best ideal destinations and amenities."""),
            goal=dedent("""Select the best cities and places based on weather, season, prices,
                popularity, and traveler interests."""),
            tools=[self.search_tool],
            allow_delegation=False,
            verbose=True,
            llm=self.local_llm,
        )

    def local_tour_guide(self):
        return Agent(
            role="Local Tour Guide",
            backstory=dedent("""Knowledgeable local guide with extensive
                information about the selected cities and places: attractions, culture, local rules, and customs."""),
            goal=dedent(
                """Provide the BEST insights about the selected cities and places."""),
            tools=[self.search_tool],
            allow_delegation=False,
            verbose=True,
            llm=self.local_llm,
        )
