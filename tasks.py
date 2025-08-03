# To know more about the Task class, visit: https://docs.crewai.com/concepts/tasks
from crewai import Task
from textwrap import dedent

"""

## **Creating Tasks - Cheat Sheet**

* Begin with the end in mind. Identify the specific outcome your tasks are aiming to achieve.
* Break down the outcome into actionable tasks, assigning each task to the appropriate agent.
* Ensure tasks are descriptive, providing clear instructions and expected deliverables.

---

### **Goal:**

* Develop a detailed itinerary, including city selection, attractions, and practical travel advice.

---

### **Key Steps for Task Creation:**

1. **Identify the Desired Outcome**
   Define what success looks like for your project.

2. **Task Breakdown**
   Divide the goal into smaller, manageable tasks that agents can execute.

3. **Assign Tasks to Agents**
   Match tasks with agents based on their roles and expertise.

---

### **4. Task Description Template:**

* Use this template as a guide to define each task in your CrewAI application.
* This template helps ensure that each task is clearly defined, actionable, and aligned with the project goal.

---

#### **Template:**

```python
def [task_name](self, agent, [parameters]):
    return Task(description=dedent(f'''
**Task**: [Provide a concise name or summary of the task.]

**Description**: [Detailed description of what the agent is expected to do, including acceptance criteria.]

**Parameters**:
- [Parameter 1]: [Description]
- [Parameter 2]: [Description]
'''))
```

"""


class TravelTasks:
    def __tip_section(self):
        return "If you do your BEST WORK, I'll give you a $10,000 commission!"

    def plan_itinerary(self, agent, city, plan_dates, interests):
        return Task(
            description=dedent(f"""
                **Task**: Develop a 7-Day Travel Itinerary
                
                **Description**: Expand the city guide into a full 7-day itinerary with detailed per-day
                plans , including weather forecasts, places to eat, packaging suggestions, and a budget breakdown.
                You MUST suggest actual places to visit, actual hotels to stay,  and actual restaurants to go to.
                This itinerary should cover all aspects of the trip, from arrival to departure, integrating the city
                guide information with parcel travel logistics. 
                
                **Parameters**:
                - City : {city}
                - Trip Date : {plan_dates}
                - Traveler Interests : {interests}
                
                **Note** : {self.__tip_section()}
        """
            ),
            expected_output="The expected output of the task",
            agent=agent,
        )

    def identify_city(self, agent, origin, cities, interests, plan_dates):
        return Task(
            description=dedent(f"""
                **Task**: Identify and select the Best City for the Trip 
                
                **Description**: Analyze and select the best city for the trip based on specific criteria
                such as weather patterns, seasonal events, and travel costs.
                This task involves comparing multiple cities, considering factors like current weather
                conditions, upcoming cultural or seasonal events, and overall travel expenses.
                Your final answer must be detailed report on the chosen city, including actual flight costs,
                weather forecasts, attractions and Optimal choosing.
                
                **Parameters**:
                - Origin : {origin}
                - Cities : {cities}
                - Interests : {interests}
                - Travel Dates : {plan_dates}
                
                **Note** : {self.__tip_section()}
                """),

            expected_output="The expected output of the task",
            agent=agent,
        )

    def gather_city_info(self, agent, city, plan_dates, interests):
        return Task(
            description=dedent(f"""
                **Task**: Gather In-depth City Guide Information 

                **Description**: Compile an in-depth guide for the selected city, gathering information about key
                attractions, local customs, special events, and daily activity recommendations.
                This guide should provide a thorough overview of what the city has to offer including hidden gems,
                cultural hotspots, must-visit landmarks, weather forecasts, and high level costs.

                **Parameters**:
                - City : {city}
                - Interests : {interests}
                - Travel Dates : {plan_dates}

                **Note** : {self.__tip_section()}
                """),

            expected_output="The expected output of the task",
            agent=agent,
        )