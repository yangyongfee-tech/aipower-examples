# Contributing to AIPower Examples

Thanks for considering a contribution. The fastest way to help: **add an example in your favorite language or framework** and open a PR.

## What we want

- **More language examples**: Go, Rust, Java, Ruby, PHP, Swift, Kotlin
- **More framework integrations**: LangChain, LlamaIndex, Vercel AI SDK, Mastra, Inngest
- **More use-case demos**: RAG, agent loops, structured output, vision, function calling
- **Production patterns**: rate-limiting, retries, fallback chains, cost dashboards

## What we don't want

- Examples that hardcode any API key (always use `os.environ` or equivalent)
- Examples that only work with one specific model (the value is showing AIPower works the same across all 16)
- Examples that don't run end-to-end (we test every PR)

## How to contribute

1. **Open an issue first** if you're planning something big — saves you time if we disagree on direction
2. **Fork** this repo
3. **Add your example** in a new folder (`go/`, `rust/`, etc.) with:
   - Working code
   - A `README.md` explaining what it does + how to run
   - Output sample (so reviewers can verify expected behavior)
4. **Test it yourself** with a real AIPower API key (10 free calls on signup at [aipower.me](https://aipower.me))
5. **Open a PR** referencing the issue

## Code standards

- **Idiomatic for the language** — match how a senior dev in that ecosystem would write it
- **No frameworks unless required** — prefer stdlib + the OpenAI SDK
- **One file per example** when possible
- **Comments explain why, not what** — code should be obvious; comments add intent

## Got an idea but not sure where to start?

Open an issue describing the use case. We'll either:
- Confirm it fits and you write it
- Tell you we already have it (link to existing example)
- Tell you it's out of scope (and why)

## License

All examples are MIT-licensed. By submitting a PR you agree your contribution is also MIT.

## Featured contributors

If you ship something cool, we'll feature it in the [main README](README.md). Open an issue with a link to your PR's example + 1-2 sentence description.

---

Questions? Open an issue or DM Frank on [X (@YangFrank169031)](https://twitter.com/YangFrank169031).
