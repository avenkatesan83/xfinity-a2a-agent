import os
import uvicorn
from dotenv import load_dotenv
from google.adk.a2a.utils.agent_to_a2a import to_a2a
from agents.billing_agent import create_agent
from agents.cards import billing_agent_card

load_dotenv()

# Load global configurations from environment variables
google_vertexai_use_vertexai = os.getenv("GOOGLE_GENAI_USE_VERTEXAI", "FALSE")
google_api_key = os.getenv("GOOGLE_API_KEY", "")
location_id = os.getenv("LOCATION_ID", "us-central1")
project_id = os.getenv("PROJECT_ID", "gen-lang-client-0842450978")

# 2. Check for the key early
if not os.getenv("GOOGLE_API_KEY"):
    print("⚠️ Warning: GOOGLE_API_KEY not found in environment.")

# Cloud Run injects PORT. Default to 8080 if not found.
PORT = int(os.environ.get("PORT", 8080))

# Initialize your components
billing_card = billing_agent_card.create_agent_card()
billing_agent_instance = create_agent()

# This MUST be at the top level so 'uvicorn main:app' can find it
app = to_a2a(
    billing_agent_instance, 
    agent_card=billing_card
)

if __name__ == "__main__":
    # Local execution only
    uvicorn.run("main:app", host="0.0.0.0", port=PORT)