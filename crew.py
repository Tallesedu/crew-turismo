from textwrap import dedent
from dotenv import load_dotenv
import os
from crewai import LLM
from crewai import Crew, Process
from agents import city_info_agent, logistics_expert_agent, itinerary_planner_agent, language_guide_agent
from tasks import city_info, plan_logistics, build_itinerary, language_guide

load_dotenv()

id_model = "gemini/gemini-2.5-flash"

gemini = LLM(
    model = id_model,
    api_key=os.getenv("GOOGLE_API_KEY")
)

crew = Crew(
  agents=[city_info_agent, logistics_expert_agent, itinerary_planner_agent, language_guide_agent],
  tasks=[city_info, plan_logistics, build_itinerary, language_guide],
  process=Process.sequential,
  full_output=True,
  share_crew=False,
  verbose=True,
  max_rpm=15
)
result = crew.kickoff()