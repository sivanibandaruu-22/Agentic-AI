#Crewai With multi agent with LLM
#pip install crewai
import os
from crewai import Agent, Task, Crew, LLM, Process

#gemini ai api key
#GEMINI_API_KEY = ""

#os.environ["GEMINI_API_KEY"]= ""
os.environ["GROQ_API_KEY"]= ""

#Gemini AI LLM
llm=LLM(
    model="ollama3.3-70-versatile",
    temperature=0.4
)

#user input for the task
#Agent 1 Event Planner

plannerAgent1=Agent(
     role="Event Planner",
     goal="Plan a birthday party for a 10 year old child",
     backstory="You are an experiencedd event planner specializing in children",
     verbose=True,
     llm=llm
)

#Agent 2 Budget Manager
budgetAgent2=Agent(
    role="Budget Manager",
    goal="Manage the budget for the birthday party and ensure the limit od budget does not exceed",
    backstory="You are a meticulous budget manager.",
    verbose=True,
    llm=llm
)

#Agent3 Risk Analyzer
riskAgent3=Agent(
    role ="Risk Analyzer",
    goal ="Find the possible event problems and identify potential risks",
    backstory ="Expert in Risk Management and You are a proactive risk ",
    verbose=True,
    llm=llm
)
event_name="Superhero Birthday Blash"
guests=200
date="2026-12-15"
budget=5000
venue="Local Community Center"

PlanningTask1=Task(
    description=f"""
Plan event : 
{event_name}

Guests: {guests}
Date: {date}
Venue: {venue}
Budget: {budget}

Give:
1.Theme suggessions
2.Activity ideas
3.Food recommendations
4.Venue decoration ideas
    """,
expected_output="Simple and creative event plan with a theme.",
agent=plannerAgent1

)

budget_task = Task(
    description=f"""
    Budget : {budget}
1.Check if budget is sufficient for the planned event and manage the expenses.
2.Track expenses and ensure all the costs are within the limit
3.Provide recommenations for cost-saving.
    """,
expected_output="Detailed Budget breakdown and recommendations for cost-saving measures.",
agent=budgetAgent2
)

risk_task3= Task(
    description="""
    Analyze Events Risks:

    Identify potential risks and challenges associated with the birthday party.
    Find the possible event probles:
1.Access the logistics of the event, including transporatation,parking and party.
2.Evaluate the safety measures in place such as crowd control.
3.weather contingencies if the event is outdoors
4.crowd management and vendor reliability
5.food shortages and other supply chain issues
""",
expected_output="Comprehensive risk analysis with identified risks and actionable mitigation strategies.",
agent=riskAgent3
)

#crew pipeline
crew= Crew(
    agents=[plannerAgent1,budgetAgent2,riskAgent3],
    tasks=[PlanningTask1,budget_task,risk_task3],
    name="Birthday party Planning Crew",
    process=Process.sequential,
    verbose=True
)

#run the crew
print("Starting the crew")
results=crew.kickoff()
print("Crew completed. Results:")
print(results)