# ContactDrive for Hermes

Connects [Hermes Agent](https://github.com/NousResearch/hermes-agent) to your ContactDrive workspace. It is an [Agent Plugins v1](https://agent-plugins.org/specification) package: a pointer to ContactDrive's hosted MCP server plus a skill that teaches the agent how to use it. It contains no code and stores no credentials.

## Install

```bash
hermes plugins install contactdrive/hermes-plugin
```

```bash
hermes plugins enable contactdrive
```

```bash
hermes mcp add contactdrive --url https://mcp.contactdrive.io/mcp --auth oauth
```

The last command opens a browser. Sign in to ContactDrive, pick the workspace, and approve what the agent may do. Hermes keeps the token and refreshes it; to switch workspaces or change what you granted, run `hermes mcp login contactdrive`. Run these in a terminal, not from inside an agent session. Start a new session afterwards so the agent picks up the tools.

Why the third command: Hermes releases up to 2026.9.24 sign in only to servers listed in `config.yaml`, and do not treat a server declared in a plugin package as an OAuth server. The `config.yaml` entry it writes takes precedence over the package's own declaration of the same server, so the plugin's skill and the signed-in server work together.

The agent can do only what you granted and what your ContactDrive role allows. It can never send an email campaign.

## What's inside

- `plugin.json`: the package manifest.
- `mcp.json`: the hosted server, `https://mcp.contactdrive.io/mcp`.
- `skills/contactdrive/`: when to use ContactDrive, how to treat CRM text, and the rules that avoid duplicate contacts and invented fields. Load it with `skill_view("contactdrive:contactdrive")`.

The workflows themselves (relationship review, meeting prep, outreach lists, logging a conversation) are served by the MCP server as prompts, so they stay in step with the tools without a plugin update.

## License

This package is licensed under the [Apache License 2.0](LICENSE). The license covers the files in this repository only. The ContactDrive service it connects to is proprietary and governed by ContactDrive's terms of service, and the license grants no right to use the ContactDrive name or trademarks.
