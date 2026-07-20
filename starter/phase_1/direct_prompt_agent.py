# Test script for DirectPromptAgent class

from workflow_agents.base_agents import DirectPromptAgent
import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

openai_api_key = os.getenv("OPENAI_API_KEY")

prompt = "What is the Capital of France?"

direct_agent = DirectPromptAgent(openai_api_key)
print(f"Prompt: {prompt}")
direct_agent_response = direct_agent.respond(prompt)

# Print the response from the agent
print(direct_agent_response)

print("Knowledge source: this answer came from gpt-3.5-turbo's general "
      "pre-trained knowledge. No system prompt, external knowledge base, or "
      "retrieval context was given to the agent, so it relied solely on what "
      "the model learned during training.")