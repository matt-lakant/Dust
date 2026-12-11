# Custom skills

One folder per skill, each with a `SKILL.md` (YAML frontmatter with `name` and `description`, instructions in the body) and optional attachments:

```
skills/
  my-skill/
    SKILL.md
    template.md
```

`.github/workflows/sync-skills.yml` uploads them to Dust on push to `main`, with Matt as editor (skills created with an API key have no editor otherwise, so nobody can find them).

| Skill | Used by | What it does |
|---|---|---|
| `support-config-change/` | SupportConfig | Turns a requested change to the Support set-up into a pull request for review |

`availability: workspace_users` in the workflow makes them usable by every workspace member.

SupportTriage also uses Dust's built-in "Create Frames" skill, which Dust provides and which is listed in the agent YAML, not here.
