# BeeAI x MCP

Visit https://beeai.dev/

### BeeAI Platform

```shell
uv tool install beeai-cli
beeai platform start
beeai ui
```

### IBM Cloud MCP Server (SSE)

```shell
ibmcloud login -r us-south --sso
ibmcloud --mcp-transport http://127.0.0.1:7777
```

### How to run examples?

```shell
poetry install
poetry run python src/agent.py
```

**Replace `agent.py` with the target file.**