# Day Trip Weather MCP Server

A Model Context Protocol (MCP) server built with Python and FastMCP that fetches live 3-day weather forecasts from the Open-Meteo API to help compare and plan day trips between **Delhi** and **Bangalore**.

## Capabilities

### Tools
* `forecast(city)`: Fetches the 3-day daily forecast (max temperature, peak precipitation chance, and max wind speed) for `Delhi` or `Bangalore`.
* `compare_forecasts(first, second)`: Fetches side-by-side forecasts for two distinct cities in a single tool call, validating inputs and handling partial API failures gracefully.

### Resources
* `trips://preferences`: Exposes user sightseeing preferences (*"I like exploring on foot. Prefer dry weather and lighter wind."*) as context for the AI host.

### Prompts
* `plan_day_trip(day)`: A parameterized prompt template instructing the AI model to compare Delhi and Bangalore for a target date, break ties using trip preferences, and suggest a rain backup.

## Tech Stack
* **Python 3.12+** & **FastMCP** (`mcp` SDK)
* **Open-Meteo API** (via Python standard library `urllib.request` — zero API key required)
* **uv** for dependency and environment management
* **Transport:** `stdio`

## Getting Started

### Prerequisites
* [uv](https://docs.astral.sh/uv/) installed
* Node.js / `npx` (optional, for testing with MCP Inspector)

### Run with MCP Inspector
```bash
uv sync
npx -y @modelcontextprotocol/inspector uv run python server.py