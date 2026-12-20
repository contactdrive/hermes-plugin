# ContactDrive for Hermes

![ContactDrive for Hermes: the people you know, now in Hermes](docs/banner.png)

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

The last command opens a browser. Sign in to ContactDrive, choose the workspaces the agent may use (one, several, or all of yours), and approve what it may do in each. Hermes keeps the token and refreshes it; to change the workspaces or what you granted, run `hermes mcp login contactdrive`. Run these in a terminal, not from inside an agent session.

Then make the agent pick up the new server. In the CLI, start a new session. If you use Hermes through the messaging gateway (Slack, Telegram and so on), restart it from a separate terminal with `hermes gateway restart`: the gateway loads new MCP servers only when it starts, and the agent cannot restart its own gateway.

Why the third command: Hermes releases up to 2026.9.24 sign in only to servers listed in `config.yaml`, and do not treat a server declared in a plugin package as an OAuth server. The `config.yaml` entry it writes takes precedence over the package's own declaration of the same server, so the plugin's skill and the signed-in server work together.

The agent can do only what you granted and what your ContactDrive role allows. It can never send an email campaign.

## Approvals

The hosted server can delete records and change workspace settings, so the package marks it untrusted for Hermes (`extensions.com.nousresearch.hermes.servers.contactdrive.trust` in `plugin.json`). Hermes then asks you before each ContactDrive tool call (Once, Session or Always, per tool), and refuses the call where nobody can answer, such as a cron job.

If you set the server up by hand in `config.yaml` instead of installing the package, add the same setting to its entry:

```yaml
mcp_servers:
  contactdrive:
    url: https://mcp.contactdrive.io/mcp
    auth: oauth
    trust: untrusted
```

The entry `hermes mcp add` writes keeps the package's `untrusted` as long as it does not set `trust` itself. Setting `trust: full` in that entry turns the approvals off.

## What's inside

- `plugin.json`: the package manifest.
- `mcp.json`: the hosted server, `https://mcp.contactdrive.io/mcp`.
- `skills/contactdrive/`: when to use ContactDrive, how to treat CRM text, and the rules that avoid duplicate contacts and invented fields. Load it with `skill_view("contactdrive:contactdrive")`.

The skill includes all four workflows for relationship review, meeting prep, outreach lists and conversation logging. You can review their [instructions](skills/contactdrive/SKILL.md#bundled-workflows) in the installed revision. The skill uses the hosted MCP tools for CRM operations and does not fetch or follow remote workflow prompts.

## License

This package is licensed under the [Apache License 2.0](LICENSE). The license covers the files in this repository only. The ContactDrive service it connects to is proprietary and governed by ContactDrive's terms of service, and the license grants no right to use the ContactDrive name or trademarks.
