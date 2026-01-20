from a2a.types import AgentCard, AgentCapabilities, AgentSkill
import os

from dotenv import load_dotenv
load_dotenv()

def create_agent_card() -> AgentCard:

    try:
        base_url = os.getenv("BASE_URL", "https://pending-deployment.run.app")

        capabilities = AgentCapabilities(streaming=True)
        skill = AgentSkill(
            id="get_billing_info",
            name="Get Billing Information",
            description="Retrieves billing information for a given account and month for the authenticated user.",
            tags=["billing", "finance"],
            examples=["What is my billing information for March 2024?", "Show me my bill for last month."]
        )
        agent_card = AgentCard(
            name="Billing Agent",
            description="An agent that handles billing related customer queries for Xfinity customers.",
            url=base_url,
            version="1.0.0",
            defaultInputModes=["text/plain"],
            defaultOutputModes=["text/plain"],
            capabilities=capabilities,
            skills=[skill]
        )
    except Exception as e:
        raise Exception(f"Failed to create agent card: {e}")

    print("✅ Billing Agent Card created.")
    return agent_card