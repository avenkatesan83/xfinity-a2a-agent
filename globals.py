from google.genai import types

llm_model_name: str = "gemini-2.5-flash-lite"

# -- Agent retry config globals --
retry_config=types.HttpRetryOptions(
    attempts=5,  # Maximum retry attempts
    exp_base=7,  # Delay multiplier
    initial_delay=1, # Initial delay before first retry (in seconds)
    http_status_codes=[429, 500, 503, 504] # Retry on these HTTP errors
)

# -- Add other global configurations as needed --
google_vertexai_use_vertexai: str = None
google_api_key: str = None
location_id: str = None
project_id: str = None