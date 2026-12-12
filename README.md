# ContactDrive for Hermes

Connects [Hermes Agent](https://github.com/NousResearch/hermes-agent) to your ContactDrive workspace. It is an [Agent Plugins v1](https://agent-plugins.org/specification) package: a pointer to ContactDrive's hosted MCP server plus a skill that teaches the agent how to use it. It contains no code and stores no credentials.

## Install

```bash
hermes plugins install contactdrive/hermes-plugin
hermes plugins enable contactdrive
hermes mcp login contactdrive
```

The last command opens a browser. Sign in to ContactDrive, pick the workspace, and approve what the agent may do. Hermes keeps the token and refreshes it; to switch workspaces or change what you granted, run `hermes mcp login contactdrive` again.

The agent can do only what you granted and what your ContactDrive role allows. It can never send an email campaign.

## What's inside

- `plugin.json`: the package manifest.
- `mcp.json`: the hosted server, `https://mcp.contactdrive.io/mcp`.
- `skills/contactdrive/`: when to use ContactDrive, how to treat CRM text, and the rules that avoid duplicate contacts and invented fields. Load it with `skill_view("contactdrive:contactdrive")`.

The workflows themselves (relationship review, meeting prep, outreach lists, logging a conversation) are served by the MCP server as prompts, so they stay in step with the tools without a plugin update.
