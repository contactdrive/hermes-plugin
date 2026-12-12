"""Validate this Agent Plugins v1 package the way a conforming client would.

Checks plugin.json and mcp.json against the spec's own JSON schemas, that both
target the same spec version, that every MCP server is a remote HTTPS entry
with no headers (credentials are client-managed, never shipped here), and that
every skill's SKILL.md frontmatter names its own directory and follows the
Agent Skills field rules Hermes enforces.

Usage: validate_package.py <package-root> <schema-dir>
"""

import json
import re
import sys
from pathlib import Path

import jsonschema
import yaml

SPEC = "https://agent-plugins.org/schemas/1.0.0/"
SKILL_NAME = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")


def main(root: Path, schemas: Path) -> list[str]:
    errors = []

    def check(name: str) -> dict | None:
        path = root / f"{name}.json"
        try:
            doc = json.loads(path.read_text())
        except (OSError, ValueError) as exc:
            errors.append(f"{path.name}: cannot read as JSON: {exc}")
            return None
        schema = json.loads((schemas / f"{name}.schema.json").read_text())
        for err in jsonschema.Draft202012Validator(schema).iter_errors(doc):
            where = "/".join(str(p) for p in err.absolute_path) or "(root)"
            errors.append(f"{path.name}: {where}: {err.message}")
        if doc.get("$schema") != f"{SPEC}{name}.schema.json":
            errors.append(f"{path.name}: $schema must be {SPEC}{name}.schema.json")
        return doc

    plugin = check("plugin")
    mcp = check("mcp")

    if mcp:
        for server, cfg in mcp.get("mcpServers", {}).items():
            if cfg.get("type") != "streamable-http":
                errors.append(f"mcp.json: {server}: expected a streamable-http server")
            if not str(cfg.get("url", "")).startswith("https://"):
                errors.append(f"mcp.json: {server}: url must be https")
            # Header values ship to every user as plain package data. Sign-in is
            # OAuth, handled by the client, so nothing here should need one.
            if cfg.get("headers"):
                errors.append(f"mcp.json: {server}: headers are not allowed; credentials are client-managed")

    skills = root / "skills"
    for skill_dir in sorted(p for p in skills.iterdir() if p.is_dir()) if skills.is_dir() else []:
        skill_md = skill_dir / "SKILL.md"
        if not skill_md.is_file():
            continue
        parts = skill_md.read_text().split("---", 2)
        if len(parts) < 3 or parts[0].strip():
            errors.append(f"{skill_md.relative_to(root)}: missing YAML frontmatter")
            continue
        meta = yaml.safe_load(parts[1]) or {}
        name, desc = meta.get("name"), meta.get("description")
        if name != skill_dir.name:
            errors.append(f"{skill_md.relative_to(root)}: name {name!r} must equal directory {skill_dir.name!r}")
        if not isinstance(name, str) or len(name) > 64 or not SKILL_NAME.match(name):
            errors.append(f"{skill_md.relative_to(root)}: name must be 1-64 lowercase letters, digits and single hyphens")
        if not isinstance(desc, str) or not desc.strip() or len(desc) > 1024:
            errors.append(f"{skill_md.relative_to(root)}: description must be 1-1024 characters")
        # The rest mirrors the Agent Skills frontmatter rules Hermes applies. A
        # violation does not fail `hermes plugins validate`; it prints a warning
        # and the skill is silently not loaded, which shipped once in 1.0.1.
        meta_map = meta.get("metadata")
        if "metadata" in meta and not (
            isinstance(meta_map, dict) and all(isinstance(k, str) and isinstance(v, str) for k, v in meta_map.items())
        ):
            errors.append(f"{skill_md.relative_to(root)}: metadata must map string keys to string values (quote numbers, no nesting)")
        for field in ("license", "allowed-tools"):
            if field in meta and not isinstance(meta[field], str):
                errors.append(f"{skill_md.relative_to(root)}: {field} must be a string")
        if "compatibility" in meta and not (isinstance(meta["compatibility"], str) and 1 <= len(meta["compatibility"]) <= 500):
            errors.append(f"{skill_md.relative_to(root)}: compatibility must be a string of 1 to 500 characters")

    if plugin is not None and not errors:
        print(f"{plugin['name']} {plugin.get('version', '')}: package is valid")
    return errors


if __name__ == "__main__":
    problems = main(Path(sys.argv[1]), Path(sys.argv[2]))
    for problem in problems:
        print(f"::error::{problem}")
    sys.exit(1 if problems else 0)
