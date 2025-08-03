from crewai import Crew
from dotenv import load_dotenv
from textwrap import dedent
from agents import TravelAgents
from tasks import TravelTasks

load_dotenv()


class TripCrew:
    def __init__(self, origin, cities, date_range, interests):
        self.origin = origin
        self.cities = cities
        self.date_range = date_range
        self.interests = interests

    def run(self):
        # Initialize agents and tasks
        agents = TravelAgents()
        tasks = TravelTasks()

        # Define agents
        expert_travel_agent = agents.expert_travel_agent()
        city_selection_expert = agents.city_selection_expert()
        local_tour_guide = agents.local_tour_guide()

        # Define tasks with agent and user inputs
        plan_itinerary = tasks.plan_itinerary(
            expert_travel_agent,
            self.cities,
            self.date_range,
            self.interests
        )

        identify_city = tasks.identify_city(
            city_selection_expert,
            self.origin,
            self.cities,
            self.interests,
            self.date_range
        )

        gather_city_info = tasks.gather_city_info(
            local_tour_guide,
            self.cities,
            self.date_range,
            self.interests
        )

        # Create the crew
        crew = Crew(
            agents=[expert_travel_agent,
                    city_selection_expert, local_tour_guide],
            tasks=[plan_itinerary, identify_city, gather_city_info],
            verbose=True
        )

        result = crew.kickoff()
        return result


if __name__ == "__main__":
    print("## Welcome to Trip_planner Crew")
    print("-------------------------------")

    origin = input("From where will you be travelling from?\n")
    cities = input(
        "What are the city options you are interested in visiting?\n")
    date_range = input(
        "What is the date range you are interested in travelling?\n")
    interests = input("What are some of your interests and hobbies?\n")

    trip_crew = TripCrew(origin, cities, date_range, interests)
    result = trip_crew.run()

    print("\n\n########################")
    print("## Here is your custom crew run result:")
    print("########################\n")
    print(result)
