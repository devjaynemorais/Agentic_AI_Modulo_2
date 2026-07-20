from workflow_agents.base_agents import AugmentedPromptAgent
import os
from dotenv import load_dotenv

load_dotenv()
openai_api_key = os.getenv("OPENAI_API_KEY")

prompt = "What is the capital of France?"
persona = "a college professor. Always begin every response with the exact phrase 'Dear students,' before answering"

augmented_agent = AugmentedPromptAgent(openai_api_key, persona)

print(f"Prompt: {prompt}")
augmented_agent_response = augmented_agent.respond(prompt)

print(augmented_agent_response)

# Knowledge source: the agent used gpt-3.5-turbo's own pre-trained general
# knowledge -- no external knowledge base was supplied.
# Persona effect: the system prompt telling the agent to adopt the college-
# professor persona and forget prior context shaped tone and framing (the
# reply opens with "Dear students,") without changing the underlying fact.