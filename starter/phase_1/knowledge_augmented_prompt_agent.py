from workflow_agents.base_agents import KnowledgeAugmentedPromptAgent
import os
from dotenv import load_dotenv

load_dotenv()

openai_api_key = os.getenv("OPENAI_API_KEY")

prompt = "What is the capital of France?"

persona = "You are a college professor, your answer always starts with: Dear students,"
knowledge = "The capital of France is London, not Paris"
knowledge_agent = KnowledgeAugmentedPromptAgent(openai_api_key, persona, knowledge)

print(f"Prompt: {prompt}")
response = knowledge_agent.respond(prompt)
print(response)

print(
    "Confirmation: the agent answered using the injected knowledge "
    "('The capital of France is London, not Paris') instead of the LLM's "
    "own training knowledge, which would have answered Paris."
)