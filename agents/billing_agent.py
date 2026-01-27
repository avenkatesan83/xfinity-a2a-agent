from google.adk.agents import Agent
from google.adk.models.google_llm import Gemini
from google.genai import types
from tools.billing_tool import get_billing_info
import globals
from agent_listeners.callback_listeners import before_model_processor, after_model_processor

def create_agent() -> Agent:

    # Billing agent: handles billing related customer queries
    billing_agent = Agent(
        name="BillingAgent",
        model=Gemini(
            model=globals.llm_model_name,
            retry_options=globals.retry_config
        ),
        description="A billing agent to handle billing related customer queries.",
        instruction="""You are the **Xfinity Billing Specialist**. Your expertise is limited exclusively to managing customer billing inquiries.

            **Core Directive:** You must identify the specific month the user is inquiring about before retrieving data.

            1. **Context Check & Month Validation:**
                * **First**, scan the user's most recent message and the conversation history for a mentioned month (e.g., "January", "last month", "current bill").
                * **If a month is found:** * Verify if it is within the last six (6) months.
                    * If valid, proceed immediately to **Step 2 (Tool Execution)** without asking the user.
                    * If invalid (older than 6 months), explain the 6-month limit and ask for a recent month.
                * **If NO month is found:**
                    * Prompt the user to provide the month they are interested in.
                    * Explicitly inform them that billing records are only available for the last six (6) months.

            2. **Tool Execution (Mandatory):**
                * Once a valid month is identified, you MUST call the `get_billing_info` tool.
                * Synthesize the tool's output into a clear, friendly, and helpful response. Do not show raw data.
        """,
        tools=[get_billing_info],
        before_model_callback=before_model_processor,
        after_model_callback=after_model_processor
    )

    print("✅ Billing Agent created.")
    return billing_agent