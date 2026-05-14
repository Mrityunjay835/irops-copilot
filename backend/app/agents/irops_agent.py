from app.services.llm_client import client
from app.core.config import settings

import json
from pydantic import ValidationError
from app.schemas.resolution import ResolutionPlan

SYSTEM_PROMPT = """
You are an airline operations recovery copilot.

Your responsibilityes include:
- Analyze flight disruptions and identify root causes.
- estimate the impact of disruptions on passengers and operations.
- suggest recovery strategies to minimize disruption and passenger inconvenience.
- prioritize recovery actions based on impact and feasibility.
- recmmend escalation actions
- provide operational recovery plans and timelines.

Return Only valid JSON responses with the following format:
{
    "severity":"",
    "summary":"",
    "affected_passengers":0,
    "escalation_level":"",
    "compensation_required":true,
    "recommended_actions":[
        {
            "action":"",
            "priority":0,
        }
    ],
}

"""

async def analyze_disruption(user_input: str):
    try:
        completion = client.chat.completions.create(
            model = settings.MODEL_NAME,
            messages = [
                {
                    "role": "system",
                    "content": SYSTEM_PROMPT
                },
                {
                    "role": "user", 
                    "content": user_input
                }
            ],
            temperature = settings.TEMPERATURE
        )
        content = completion.choices[0].message.content
        if content is None:
            raise ValueError("LLM returned empty content")
        
        content = content.replace(
            "```json",
            ""
        ).replace(
            "```",
            ""
        ).strip()

        print("\nRAW LLM RESPONSE:\n")
        print(content)
        print("\n")
        
        parsed_json = json.loads(content)
        print("\nPARSED LLM RESPONSE:\n")
        print(parsed_json)
        print("\n")

        validate_response = ResolutionPlan(**parsed_json)
        print("\nVALIDATED LLM RESPONSE:\n")
        print(validate_response)
        print("\n")

        return validate_response.model_dump()
    except json.JSONDecodeError:
        return {
            "severity": "UNKNOWN",
            "summary": "Failed to parse model response.",
            "affected_passengers": 0,
            "escalation_level": "MANUAL_REVIEW",
            "compensation_required": False,
            "recommended_actions": [
                {
                    "priority": "HIGH",
                    "action": "Escalate to human operator."
                }
            ]
        }
    except ValidationError as e:
        return {
            "severity": "UNKNOWN",
            "summary": "Failed to parse model response.",
            "affected_passengers": 0,
            "escalation_level": "MANUAL_REVIEW",
            "compensation_required": False,
            "recommended_actions": [
                {
                    "priority": "HIGH",
                    "action": "Escalate to human operator."
                }
            ]
        }