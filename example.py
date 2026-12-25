from farlook_pydantic_ai import farlook_extract, farlook_search, tools
from pydantic_ai import Agent

agent = Agent(tools=tools)
hits = farlook_search("Python venv")
if hits:
    print(farlook_extract(str(hits[0].url)))
