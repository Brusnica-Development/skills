# Brusnica Development skills

Agent skills from [Brusnica Development](https://brusnica.dev), a software studio that builds websites, Telegram bots, CRM systems and AI integrations. Each skill lives in its own folder under `skills/`, with a `SKILL.md`, a README and any references it needs.

## Catalog

| Skill | What it does | Download |
| --- | --- | --- |
| [GEO audit](skills/geo-audit/) | Checks how visible a website is to ChatGPT, Claude and Perplexity — crawler access, content without JavaScript, entity markup, answer-first copy — with evidence for every finding, and fixes it in your codebase. | [.skill](packages/geo-audit.skill) |
| [Schema graph](skills/schema-graph/) | Adds schema.org JSON-LD to a whole site as one connected graph: the organization declared once under a stable `@id`, every page pointing to it. | [.skill](packages/schema-graph.skill) |

Free browser tools that pair with these skills: [brusnica.dev/en/tools](https://brusnica.dev/en/tools).

## Install in Claude Code

Copy a skill's **whole folder** from `skills/` into your skills directory:

- personal: `~/.claude/skills/<skill-name>/` (Windows: `%USERPROFILE%\.claude\skills\<skill-name>\`)
- one project: `<project>/.claude/skills/<skill-name>/`

```bash
git clone https://github.com/Brusnica-Development/skills.git brusnica-skills
mkdir -p ~/.claude/skills
cp -R brusnica-skills/skills/geo-audit ~/.claude/skills/
```

Restart Claude Code, then ask for the task in your own words — "run a GEO audit on example.com". See Anthropic's [Agent Skills overview](https://docs.claude.com/en/docs/agents-and-tools/agent-skills/overview) for how skills load.

## Install in the Claude app

Download a `.skill` file from `packages/` (GitHub's **Download raw file** button), open it in the Claude app and choose **Save skill**.

## Read before installing

Skills run on your computer with your files and network. Read `SKILL.md` and the references before you install one — they are plain text.

## На русском

Скиллы для Claude от студии [Brusnica Development](https://brusnica.dev): GEO-аудит сайта (как сайт видят ChatGPT, Claude и Perplexity) и микроразметка schema.org связанным графом. Установка — скопировать папку скилла в `~/.claude/skills/` или открыть `.skill`-файл в приложении Claude. Бесплатные онлайн-инструменты в пару к скиллам: [brusnica.dev/tools](https://brusnica.dev/tools).

## Contributing

Each skill is a self-contained folder: `SKILL.md` (frontmatter `name` matching the folder, and a `description`), `README.md`, optional `references/` and `scripts/`. Add it to `catalog.json` and run `python3 scripts/package.py` to rebuild `packages/`.

## License

[MIT](LICENSE). Use, change and share the skills freely; keep the copyright notice.
