from workflow_agents.base_agents import (
    ActionPlanningAgent,
    KnowledgeAugmentedPromptAgent,
    EvaluationAgent,
    RoutingAgent,
)

import os
from dotenv import load_dotenv
load_dotenv()

openai_api_key = os.getenv("OPENAI_API_KEY")

# load the product spec
with open("Product-Spec-Email-Router.txt", "r", encoding="utf-8") as f:
    product_spec = f.read()

# Instantiate all the agents

# Action Planning Agent
knowledge_action_planning = (
    "Stories are defined from a product spec by identifying a "
    "persona, an action, and a desired outcome for each story. "
    "Each story represents a specific functionality of the product "
    "described in the specification. \n"
    "Features are defined by grouping related user stories. \n"
    "Tasks are defined for each story and represent the engineering "
    "work required to develop the product. \n"
    "A development Plan for a product contains all these components"
)
action_planning_agent = ActionPlanningAgent(openai_api_key, knowledge_action_planning)

# Product Manager - Knowledge Augmented Prompt Agent
persona_product_manager = "You are a Product Manager, you are responsible for defining the user stories for a product."
knowledge_product_manager = (
    "Stories are defined by writing sentences with a persona, an action, and a desired outcome. "
    "The sentences always start with: As a "
    "Write several stories for the product spec below, where the personas are the different users of the product. \n"
    f"{product_spec}"
)
product_manager_knowledge_agent = KnowledgeAugmentedPromptAgent(
    openai_api_key, persona_product_manager, knowledge_product_manager
)

# Product Manager - Evaluation Agent
persona_product_manager_eval = "You are an evaluation agent that checks the answers of other worker agents"
product_manager_evaluation_criteria = (
    "The answer should be stories that follow the following structure: "
    "As a [type of user], I want [an action or feature] so that [benefit/value]."
)
product_manager_evaluation_agent = EvaluationAgent(
    openai_api_key,
    persona_product_manager_eval,
    product_manager_evaluation_criteria,
    product_manager_knowledge_agent,
    10
)

# Program Manager - Knowledge Augmented Prompt Agent
persona_program_manager = "You are a Program Manager, you are responsible for defining the features for a product."
knowledge_program_manager = (
    "Features of a product are defined by organizing similar user stories into cohesive groups. "
    "Define product features only for the Email Router product described below. "
    "For every feature, output plain text using exactly these four literal field labels, "
    "one per line, in this order: 'Feature Name:', 'Description:', 'Key Functionality:', "
    "'User Benefit:'. Do not use markdown headers (no '#', '##', '###'), do not rename the "
    "labels (e.g. do not write just 'Feature:'), and do not omit any of the four labels. "
    "Do not invent unrelated features such as social media, chat, login, or generic user profiles.\n\n"
    f"Product Specification:\n{product_spec}"
)
program_manager_knowledge_agent = KnowledgeAugmentedPromptAgent(
    openai_api_key, persona_program_manager, knowledge_program_manager
)

# Program Manager - Evaluation Agent
persona_program_manager_eval = "You are an evaluation agent that checks the answers of other worker agents."

program_manager_evaluation_criteria = (
    "The answer should be product features that follow the following structure: "
    "Feature Name: A clear, concise title that identifies the capability\n"
    "Description: A brief explanation of what the feature does and its purpose\n"
    "Key Functionality: The specific capabilities or actions the feature provides\n"
    "User Benefit: How this feature creates value for the user\n"
    "Answer No if the literal labels 'Feature Name:', 'Description:', "
    "'Key Functionality:', and 'User Benefit:' are not each present verbatim for "
    "every feature. Markdown headers (e.g. '### Feature: X') or renamed labels "
    "(e.g. 'Feature:' instead of 'Feature Name:') do NOT satisfy this criteria "
    "and must be marked No, even if the content is otherwise well-organized. "
    "Every feature must also be grounded in the Email Router product specification "
    "(email ingestion, classification, RAG responses, SME routing, dashboards, "
    "routing rules, manual override, privacy, or security). Reject any feature "
    "that is generic or unrelated to the Email Router, such as social media, "
    "chat, login, or profile management, even if the formatting is correct."
)
program_manager_evaluation_agent = EvaluationAgent(
    openai_api_key,
    persona_program_manager_eval,
    program_manager_evaluation_criteria,
    program_manager_knowledge_agent,
    10
)

# Development Engineer - Knowledge Augmented Prompt Agent
persona_dev_engineer = "You are a Development Engineer, you are responsible for defining the development tasks for a product."
knowledge_dev_engineer = (
    "Development tasks are defined by identifying what needs to be built to implement each user story. "
    "Define engineering tasks only for the Email Router product described below. "
    "Tasks must relate to email ingestion, classification, RAG responses, SME routing, "
    "dashboards, routing rules, manual override, privacy, or security. "
    "For every task, output plain text using exactly these seven literal field labels, "
    "one per line, in this order: 'Task ID:', 'Task Title:', 'Related User Story:', "
    "'Description:', 'Acceptance Criteria:', 'Estimated Effort:', 'Dependencies:'. "
    "Do not use markdown headers or bullet points in place of these labels, do not "
    "rename them, and do not omit any of the seven labels. "
    "Do not invent unrelated tasks such as social media, chat, login, or generic user profiles.\n\n"
    f"Product Specification:\n{product_spec}"
)
development_engineer_knowledge_agent = KnowledgeAugmentedPromptAgent(
    openai_api_key, persona_dev_engineer, knowledge_dev_engineer
)

# Development Engineer - Evaluation Agent
persona_dev_engineer_eval = "You are an evaluation agent that checks the answers of other worker agents."
development_engineer_evaluation_criteria = (
    "The answer should be tasks following this exact structure: "
    "Task ID: A unique identifier for tracking purposes\n"
    "Task Title: Brief description of the specific development work\n"
    "Related User Story: Reference to the parent user story\n"
    "Description: Detailed explanation of the technical work required\n"
    "Acceptance Criteria: Specific requirements that must be met for completion\n"
    "Estimated Effort: Time or complexity estimation\n"
    "Dependencies: Any tasks that must be completed first\n"
    "Answer No if the literal labels 'Task ID:', 'Task Title:', 'Related User Story:', "
    "'Description:', 'Acceptance Criteria:', 'Estimated Effort:', and 'Dependencies:' "
    "are not each present verbatim for every task. Markdown headers, numbered bullet "
    "lists (e.g. '- Task 1: ...'), or renamed labels do NOT satisfy this criteria and "
    "must be marked No, even if the content is otherwise well-organized. "
    "Every task must also be grounded in the Email Router product specification "
    "(email ingestion, classification, RAG responses, SME routing, dashboards, "
    "routing rules, manual override, privacy, or security). Reject any task that "
    "is generic or unrelated to the Email Router, such as social media, chat, "
    "login, or profile management, even if the formatting is correct."
)
development_engineer_evaluation_agent = EvaluationAgent(
    openai_api_key,
    persona_dev_engineer_eval,
    development_engineer_evaluation_criteria,
    development_engineer_knowledge_agent,
    10
)


# Routing Agent
routing_agent = RoutingAgent(openai_api_key, [])
routing_agent.agents = [
    {
        "name": "Product Manager",
        "description": "Responsible for defining product personas and user stories only. Does not define features or tasks. Does not group stories.",
        "func": lambda x: product_manager_support_function(x)
    },
    {
        "name": "Program Manager",
        "description": "Responsible for defining product features by grouping related user stories. Does not define user stories or engineering tasks.",
        "func": lambda x: program_manager_support_function(x)
    },
    {
        "name": "Development Engineer",
        "description": "Responsible for defining engineering tasks required to build each user story. Does not define user stories or product features.",
        "func": lambda x: development_engineer_support_function(x)
    }
]

# Job function persona support functions
def product_manager_support_function(query):
    response_from_knowledge_agent = product_manager_knowledge_agent.respond(query)
    evaluation_result = product_manager_evaluation_agent.evaluate(response_from_knowledge_agent)
    return evaluation_result["final_response"]

def program_manager_support_function(query):
    response_from_knowledge_agent = program_manager_knowledge_agent.respond(query)
    evaluation_result = program_manager_evaluation_agent.evaluate(response_from_knowledge_agent)
    return evaluation_result["final_response"]

def development_engineer_support_function(query):
    response_from_knowledge_agent = development_engineer_knowledge_agent.respond(query)
    evaluation_result = development_engineer_evaluation_agent.evaluate(response_from_knowledge_agent)
    return evaluation_result["final_response"]

# Run the workflow

print("\n*** Workflow execution started ***\n")
# Workflow Prompt
# ****
workflow_prompt = (
    "Create a comprehensive development plan for this product that includes: "
    "user stories for each type of user, product features grouping those stories, "
    "and detailed engineering tasks for each user story."
)
# ****
print(f"Task to complete in this workflow, workflow prompt = {workflow_prompt}")

print("\nDefining workflow steps from the workflow prompt")
workflow_steps = action_planning_agent.extract_steps_from_prompt(workflow_prompt)

completed_steps = []
context = f"Email Router product specification:\n{product_spec}\n"

for step in workflow_steps:
    print(f"\nProcessing step: {step}")
    routed_query = f"Use only this context:\n{context}\n\nCurrent step:\n{step}"
    result = routing_agent.route(routed_query)
    completed_steps.append(result)
    context += f"\n\nStep: {step}\nResult:\n{result}"
    print(f"Result of this step:\n{result}")

print("\n*** Workflow execution completed ***\n")
print("Final output of the workflow:")
print("\n\n".join(completed_steps))