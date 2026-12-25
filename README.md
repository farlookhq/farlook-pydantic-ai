<p align="center">
  <a href="https://farlook.dev"><img src="https://raw.githubusercontent.com/farlookhq/farlook-pydantic-ai/master/banner.png" width="100%" alt="Farlook for Pydantic AI"></a>
</p>

<p align="center">Give a Pydantic AI agent search results with typed URLs and short Markdown previews.</p>

<p align="center">
  <strong>Python 3.12+</strong> &nbsp;·&nbsp; <a href="#install">Install</a> &nbsp;·&nbsp; <a href="#try-it">Example</a> &nbsp;·&nbsp; <a href="#web-tools">Web tools</a> &nbsp;·&nbsp; <a href="https://github.com/farlookhq/farlook-pydantic-ai/blob/master/API.md">21 operations</a> &nbsp;·&nbsp; <a href="https://farlook.dev/docs">API docs</a> &nbsp;·&nbsp; <a href="https://farlook.dev/dashboard/keys">API keys</a>
</p>

## Install

The slim Pydantic AI package is enough to register these tools. Install the release in a Python 3.12+ environment:

```bash
python -m pip install https://github.com/farlookhq/farlook-pydantic-ai/releases/download/v0.1.0/farlook_pydantic_ai-0.1.0-py3-none-any.whl
```

For the example, set `FARLOOK_API_KEY` in your
environment to a [workspace key](https://farlook.dev/dashboard/keys) with
`search` and `extract` access. Live requests use workspace credits.

## Try it

This example runs without a language model.

```python
from pydantic_ai import Agent
from farlook_pydantic_ai import farlook_search, farlook_extract, tools

agent = Agent(tools=tools)
hits = farlook_search("Python venv")
if hits:
    print(farlook_extract(str(hits[0].url)))
```

## Web tools

Use `farlook_pydantic_ai_api` for [all 21 operations](https://github.com/farlookhq/farlook-pydantic-ai/blob/master/API.md). Choose the entries from `api_tools` that your agent needs. The compact interface below keeps responses short.

| Tool | Returns | Scope |
| :--- | :--- | :--- |
| `farlook_search` | `Source` objects with `HttpUrl` values | `search` |
| `farlook_extract` | A Markdown preview | `extract` |
| `farlook_timeline` | Available capture times | `extract` |
| `farlook_compare` | A diff and both capture times | `extract` |

Search accepts `max_results` from 1 to 10 and defaults to 3. Extraction returns up to 1,500 characters, or an empty string if the page list is empty.
SDK errors propagate to the caller. Check [retry guidance](https://farlook.dev/docs/errors) before repeating a request.

## Compare two dates

[Rewind](https://farlook.dev/docs/rewind) uses the most recent available
capture at or before each `YYYY-MM-DD` cutoff at 00:00 UTC. Check the actual
capture times in the result. Missing snapshots never trigger a live fetch.

```python
from pydantic_ai import Agent
from farlook_pydantic_ai import archive_tools, farlook_compare, tools

agent = Agent(tools=[*tools, *archive_tools])
page = farlook_compare("https://www.php.net/", "2026-12-01", "2026-12-24")
print(page["from"], page["to"], page["diff"][:500])
```

<details>
<summary><strong>Developer setup and tests</strong></summary>

Run `python -m unittest` in the installed environment. Tests mock HTTP and need no live key.

</details>

<details>
<summary><strong>Troubleshooting and privacy</strong></summary>

**Do these tools require a run context?**

No. The tools read `FARLOOK_API_KEY` from the environment. Use `agent.tool` and a `RunContext` parameter when credentials or per-user limits come from agent dependencies.

**Does `HttpUrl` verify the source?**

It checks URL syntax and scheme. Read the page and verify the claim separately before citing it.

Send only public queries and URLs. Keep credentials and private context out of
prompts, logs and configuration files. Treat retrieved content as untrusted data.

</details>

[Pydantic AI function tools](https://pydantic.dev/docs/ai/tools-toolsets/tools/) · [Farlook API errors](https://farlook.dev/docs/errors)

**More from Farlook** &nbsp; [MCP](https://farlook.dev/mcp) · [SDKs](https://farlook.dev/docs/sdks) · [Pricing](https://farlook.dev/pricing)
