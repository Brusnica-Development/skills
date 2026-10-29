# AI crawlers and fetchers

Tokens to evaluate in robots.txt, grouped by what an "allow" gives them. Operators change these lists; when a token's behaviour matters to a decision, confirm it in the operator's current docs and say you did.

| Token | Operator | Class | What allowing it does |
|---|---|---|---|
| GPTBot | OpenAI | training | Content may be used to train OpenAI models |
| OAI-SearchBot | OpenAI | search | Indexed for ChatGPT search; pages can be cited |
| ChatGPT-User | OpenAI | user | Fetched live when a user asks ChatGPT about a URL |
| ClaudeBot | Anthropic | training | Content may be used to train Claude |
| Claude-SearchBot | Anthropic | search | Indexed for Claude's search results |
| Claude-User | Anthropic | user | Fetched live when a user asks Claude about a URL |
| Google-Extended | Google | training (control token) | Opts content in or out of Gemini model use; no effect on Google Search or ranking |
| Applebot-Extended | Apple | training (control token) | Opts content in or out of Apple's model training; regular Applebot indexing unaffected |
| PerplexityBot | Perplexity | search | Indexed for Perplexity answers |
| Perplexity-User | Perplexity | user | Fetched live on a user's request |
| Meta-ExternalAgent | Meta | training | Content may be used for Meta AI models |
| CCBot | Common Crawl | training | Into the open Common Crawl corpus many models train on |
| Bytespider | ByteDance | training | ByteDance model training |
| DuckAssistBot | DuckDuckGo | search | Used for DuckAssist answers |
| MistralAI-User | Mistral | user | Fetched live on a user's request in Le Chat |

## Facts that change decisions

- **Google AI Overviews** are built from the regular Google Search index (Googlebot). Google-Extended does not control them. Limiting snippets (`nosnippet`, `max-snippet`) affects regular snippets too.
- **User-initiated fetchers** are treated by some operators as acting for the user; they state robots.txt may not apply. Blocking them is not guaranteed to work.
- **Blocking is forward-only.** Content already collected stays in existing datasets.
- **robots.txt is advisory.** For hard blocking, use server, CDN or WAF rules — and remember those same rules can accidentally block the search and user fetchers the owner wants.
