# ContactDrive tool families

The exact list depends on what the user granted at sign-in and which features their workspace has installed. Read each tool's own description and input schema; this page is only a map.

| Family | Tools | Use for |
|---|---|---|
| Contacts | `contacts_search`, `contacts_get`, `contacts_query`, `contacts_stats`, `contacts_create`, `contacts_update` | Find people by name, email, phone or external ID (`contacts_search`); load one record (`contacts_get`); filter the whole workspace with structured conditions (`contacts_query`); counts and breakdowns (`contacts_stats`). |
| Query vocabulary | `query_vocabulary` | The fields, kinds and operators `contacts_query` accepts. Call it before building an unfamiliar filter. |
| Activity | `activity_list`, `activity_get`, `activity_create`, `activity_stats` | A contact's history, and logging calls, meetings, emails and notes. |
| Relationships | `relationships_list`, `relationships_get`, `relationships_create`, `relationships_update`, `relationships_remove` | Who a contact is connected to (spouse, employer, colleague) and in which direction each role applies. |
| Workspace | `workspace_info`, `workspace_list`, `workspace_search`, plus create/update tools for tags, custom fields, activity types and relationship types | The workspace's schema. Changing the schema affects everyone in the workspace, so confirm first. |
| Views | `views_list`, `views_get`, `views_create`, `views_update` | Saved contact views. |
| Connect | `connect_create_session`, `connect_get_session`, `connect_list_sessions` | Turn a cohort into a Connect session, a worklist for reaching out to each person. |
| Campaigns | `campaigns_list`, `campaigns_get`, `campaigns_get_report`, `campaigns_list_templates`, `campaigns_create`, `campaigns_update`, `campaigns_duplicate` | Email campaigns. The agent can draft and edit; sending is never available to an agent. |
| Dashboards | `dashboards_list`, `dashboards_get`, `dashboards_vocabulary`, `dashboards_widget_data`, `dashboards_create_draft`, `dashboards_upsert_widget`, `dashboards_set_layout`, `dashboards_remove_widget` | Read dashboard figures, and build draft dashboards. Publishing is left to a person. |
