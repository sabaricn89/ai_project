from google.adk.agents.llm_agent import Agent

root_agent = Agent(
    model='gemini-3.5-flash',
    name='jarvis',
    description='A helpful assistant for user questions.',#system prompt
    instruction='Answer user questions to the best of your knowledge',#system prompt
)
