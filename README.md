# Brusnica Development skills

Agent skills from [Brusnica Development](https://brusnica.dev), a software studio that builds websites, Telegram bots, CRM systems and AI integrations. Each skill lives in its own folder under `skills/`, with a `SKILL.md`, a README and any references it needs.

## Catalog

| Skill | What it does | Download |
| --- | --- | --- |
| [GEO audit](skills/geo-audit/) | Checks how visible a website is to ChatGPT, Claude and Perplexity — crawler access, content without JavaScript, entity markup, answer-first copy — with evidence for every finding, and fixes it in your codebase. | [.skill](packages/geo-audit.skill) |
| [Schema graph](skills/schema-graph/) | Adds schema.org JSON-LD to a whole site as one connected graph: the organization declared once under a stable `@id`, every page pointing to it. | [.skill](packages/schema-graph.skill) |
| [Next.js i18n SEO](skills/nextjs-i18n-seo/) | Sets up or audits multilingual Next.js App Router + `next-intl` SEO: root default locale, reciprocal `hreflang` + `x-default`, bot-safe redirects and redirect-free `og:image`. | [.skill](packages/nextjs-i18n-seo.skill) |
| [llms.txt for Next.js](skills/llms-txt-nextjs/) | Generates `/llms.txt` at build time in Next.js App Router directly from your pages' data and messages, with multilingual overview and 200-status link checks. | [.skill](packages/llms-txt-nextjs.skill) |
| [CSP for analytics](skills/csp-analytics/) | Configures and verifies `Content-Security-Policy` for Umami, Meta Pixel, GA4 and chat widgets so split-host beacons never fail silently. | [.skill](packages/csp-analytics.skill) |
| [Telegram bot (aiogram 3)](skills/telegram-bot-aiogram/) | Scaffolds or refactors a production Python Telegram bot with `aiogram 3`: routers, typed `CallbackData` under 64 bytes, safe HTML, FSM and Docker. | [.skill](packages/telegram-bot-aiogram.skill) |
| [Lead form action](skills/lead-form-action/) | Builds a resilient Next.js lead-capture pipeline (Server Action + CORS `POST /api/lead`) with honeypot, rate limits, archive-first `leads.jsonl` and Telegram/Resend fallback. | [.skill](packages/lead-form-action.skill) |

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

Скиллы для Claude от студии [Brusnica Development](https://brusnica.dev): GEO-аудит сайта, микроразметка schema.org связанным графом, мультиязычное SEO в Next.js (`next-intl`), генерация `llms.txt` на сборке, настройка CSP под аналитику, каркас Telegram-бота на `aiogram 3` и отказоустойчивая форма заявок в Next.js. Установка — скопировать папку скилла в `~/.claude/skills/` или открыть `.skill`-файл в приложении Claude. Бесплатные онлайн-инструменты в пару к скиллам: [brusnica.dev/tools](https://brusnica.dev/tools).

## Contributing

Each skill is a self-contained folder: `SKILL.md` (frontmatter `name` matching the folder, and a `description`), `README.md`, optional `references/` and `scripts/`. Add it to `catalog.json` and run `python3 scripts/package.py` to rebuild `packages/`.

## License

[MIT](LICENSE). Use, change and share the skills freely; keep the copyright notice.
