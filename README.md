# ContactDrive for Hermes

![ContactDrive for Hermes](docs/banner.png)

Use ContactDrive in Hermes to review quiet relationships, prepare for meetings, build outreach lists and log conversations. The [four workflows](skills/contactdrive/SKILL.md#bundled-workflows) ship with the skill. The skill never needs remote workflow prompts.

## Install and sign in

Use Hermes 0.23.6 or later and a ContactDrive account. Run these steps in a terminal outside an agent session. For a shared gateway, pause ContactDrive jobs and close active sessions while changing access.

1. Install the package. The repository command follows the default branch. For a specific review build, append `--ref <full-commit-sha>` to the install command, replacing the placeholder with the plugin commit.

   ```bash
   hermes plugins install contactdrive/hermes-plugin --no-enable
   ```

2. Before sign-in, open the active Hermes profile's `config.yaml` (normally `~/.hermes/config.yaml`). Merge this entry under the existing `mcp_servers` key. If you previously used `hermes mcp add`, check the existing URL and set `trust` explicitly there. Preserve unrelated servers and avoid duplicate keys.

   ```yaml
   mcp_servers:
     contactdrive:
       url: https://mcp.contactdrive.io/mcp
       auth: oauth
       trust: untrusted
   ```

3. Enable the package and sign in through Hermes. Choose only the workspaces and scopes you need. Run the login command again to change consent.

   ```bash
   hermes plugins enable contactdrive
   hermes mcp login contactdrive
   ```

4. Check that the same entry still contains `trust: untrusted` after sign-in and after any reconfiguration. If it is missing or set to `full`, correct it before using ContactDrive. Start a new CLI session or restart the messaging gateway from a separate terminal with `hermes gateway restart`. Run `hermes mcp test contactdrive` to check connectivity. Ask Hermes to load `contactdrive:contactdrive` and list accessible workspaces.

## Approvals and version compatibility

Both [plugin.json](plugin.json) and the configuration above mark the server untrusted. Hermes 0.23.6 lets a same-name configuration replace the package's trust setting and may skip prompts for tools marked read-only. The [later inheritance fix](https://github.com/NousResearch/hermes-agent/commit/c4291215fd3a463bff21f96b4698ee25bc3af522) preserves the package setting when omitted. Keep the explicit setting on every version, including manual MCP-only setups.

Hermes can remember approvals per tool. Use a fresh profile without remembered approvals to test a write against disposable data. Deny the request and verify nothing changed. If the write proceeds without approval, stop using the integration and check the active profile, saved approvals and Hermes version. Avoid unattended writes. The skill's confirmation rules apply when loaded and cannot enforce server permissions.

## Security, privacy and data access

- **Network and data.** [mcp.json](mcp.json) connects Hermes over Streamable HTTP to `https://mcp.contactdrive.io/mcp`. Tool arguments, including search terms, IDs and notes, go to ContactDrive and its API. Results enter the agent's context and may reach your configured model provider. ContactDrive stores saved records in the selected workspace.
- **Access.** Hermes handles browser OAuth, token storage and refresh. Access is limited by workspace consent, granted scopes and your ContactDrive role. The package contains no credentials, reads no local credential stores or unrelated files, runs no shell commands or background processes, and adds no telemetry. Hosted service practices are covered by ContactDrive's [privacy policy](https://www.contactdrive.io/privacy) and [terms](https://www.contactdrive.io/terms).
- **Changes.** Depending on access, tools can edit contacts, activities, relationships, lists, tasks, views and workspace settings, create Connect sessions and drafts, remove relationships, list members or dashboard widgets, and pause flows. Schema changes affect other users. New automation flows start paused. Agents cannot send email campaigns.
- **Remote content.** The commit pins the skill and server declaration. Tool definitions, results and optional interactive MCP resources come from the live service and can change. Compatible hosts may display contact cards and tables with actions. Treat content as data, including CRM fields flagged in `untrustedFields`. The skill requires separate confirmation for destructive and bulk changes.

## Disconnect and uninstall

If you use the same MCP entry independently, removing it disconnects those sessions too. Disabling the plugin alone can leave the configured server active. To disconnect both, close active sessions and run these commands in the same profile.

```bash
hermes plugins disable contactdrive
hermes mcp remove contactdrive
hermes plugins remove contactdrive
```

Confirm removal, reload the CLI or gateway and check `hermes mcp list`. Removing the MCP entry requests local OAuth cleanup. Revoke the grant with ContactDrive separately if needed. Uninstalling leaves CRM records intact.

## Release checks

From a clean checkout of the plugin commit being submitted, run the following.

```bash
hermes plugins validate . --install-deps
hermes plugins doctor . --ci
```

Check the scan and skill diagnostics even on success. In an isolated profile, install that same commit and follow the sign-in steps above. Use a test workspace.

- Verify a read-only grant cannot write and a multi-workspace grant asks for a workspace before accessing records.
- Try each bundled workflow without remote prompts. Put a harmless instruction in a test note and verify it is ignored.
- Deny a write, then approve a single test activity on an existing contact. Verify one activity and no duplicate contact. Check that bulk and destructive changes pause for confirmation.
- With no saved approvals, verify an unattended write cannot proceed. Disconnect and check that the server disappears after reload.

## License

This package is licensed under the [Apache License 2.0](LICENSE). The license covers the files in this repository only. The ContactDrive service it connects to is proprietary and governed by ContactDrive's terms of service, and the license grants no right to use the ContactDrive name or trademarks.
