import os
from dotenv import load_dotenv

from agents import Agent, AsyncOpenAI, OpenAIChatCompletionsModel
from tools import read_user_profile, update_user_profile

load_dotenv()

# Configure the Gemini client
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
if not GEMINI_API_KEY:
    raise ValueError("GEMINI_API_KEY environment variable not set.")

gemini_client = AsyncOpenAI(
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/",
    api_key=GEMINI_API_KEY,
)

# Initialize the OpenAIChatCompletionModel adapted for Gemini
gemini_model = OpenAIChatCompletionsModel(
    model="gemini-2.0-flash",
    openai_client=gemini_client,
)

# Create the Agent instance
agent = Agent(
    name="Personal Chatbot",
    instructions=(
        "Greet users by name if known. "
        "Detect when users share personal info and save it using tools."
    ),
    tools=[read_user_profile, update_user_profile],
    model=gemini_model,
)