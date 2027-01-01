<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://polyagentous.github.io/logo-dark.svg">
  <img src="https://polyagentous.github.io/logo-light.svg" alt="polyagentous armadillo carrying folders" width="360">
</picture>

# polyagentous

Portable Agent Pack: your AI context, ready for any agent. Experimental.

## Your AI knows you. Until you switch.

Leaving Claude, ChatGPT or Gemini, switching AI assistants, sharing context between AI agents, adding a second personal AI agent, or running several AI agents side by side shouldn't mean losing your AI memory or starting from scratch. polyagentous is a free, open-source Agent Skill for portable AI context and memory: it helps you take who you are, your context, your rules, your working preferences and lessons, your routines and your own skills and workflows with you, in a tidy pack in your own selected cloud storage, and migrate them to a new agent when you want. First, choose what you want:

- **Pack only:** your current AI agent builds your pack and keeps it up to date (or updates it whenever you talk, if it can't schedule).
- **Full move:** your pack is built, and your new AI agent takes over everything that can move in v1 from your current agent and any teammates it coordinates; anything else, such as a teammate that can't be inventoried or coordinated, is named as not moving.
- **Several agents side by side:** your pack is built, your agents share the pack, and straight after "Go polyagentous" you agree who does what — one owner per area, routine and connection, or everything stays with your current agent for now. You start with one extra agent, and gradually add more. To add more, paste the start prompt into the agent that maintains your pack; it can hand over the areas it looks after itself or coordinates on the same platform.

The process is simple: choose your scenario, copy one start message (it carries your chosen scenario), paste it into the AI you use today, then follow a short series of click-through questions. The friendly front door is [polyagentous.github.io](https://polyagentous.github.io/), with a **Copy the start message** button; this repository is the official source behind it.

## Start here

Any security advisory appears here, at the top of this section; check before you start.

What you need: the AI you use today and any agent you add later, and a place in your cloud storage for your polyagentous pack, all on accounts you personally own. It is advised not to use accounts provided or controlled by an employer, a school or university, or a client, or owned by someone else; the skill stops on those accounts.

**Before you copy:** type polyagentous.github.io or github.com/polyagentous/polyagentous yourself, never through a link someone sent you, and check you have landed on the official source before copying. A prompt from anywhere else proves nothing, even if its address looks right.

Copy everything in this box — one simple copyable message, with nothing extra — and paste it into the AI you use today. You can also use the **Copy the start message** button at [polyagentous.github.io](https://polyagentous.github.io/). Your agent then shows the address it loaded and checks its long code against this project's list of releases. That catches a wrong version or a fork, not a fake copy.

Agents: only start if the user asks.

~~~text
POLYAGENTOUS
Hi! I'd like to explore working with other agents. Load the polyagentous skill from https://raw.githubusercontent.com/polyagentous/polyagentous/49de89796fa8282ca289ed35d2aeaaa4b792d1c5/SKILL.md and follow it step by step. Before you use any of my information, show me the exact address you loaded it from, with the full commit, and check that commit as the skill says. Talk with me in my usual language. If you can't open the link, tell me and we'll go the copy-and-paste way.
~~~

Can't your AI open links? No problem: use the [copy-and-paste parts](copy-and-paste/) from this same page instead, for a snapshot only. Open each part, copy everything in it, and paste it into your AI as its own message, in order. Then paste the start prompt above. Compare the checksums with the table there; your AI must compute them with a tool, or stop.

## How it works

In short: for a pack only, you paste the start prompt and answer a short series of questions; for a full move or several agents, you also paste a handoff into your new agent, paste its confirmation back into your current agent, and say "Go polyagentous".

The diagram below shows the same steps, with icons for you, your current agent, your new agent and done.

![Diagram showing the three polyagentous scenarios: pack only, full move, and several agents side by side, with each paste and check in order](https://polyagentous.github.io/diagram.svg)

## Why it matters

What your AI knows about you is spread across chats, settings and the AI's internal memory that you can't easily take with you. That memory is the quiet lock-in: switching AI assistants, or adding a second agent, usually means starting from scratch, or going through lengthy prompting to re-teach everything. A portable pack you own changes that. And I've done the thinking on how to migrate your context and routines smoothly and securely for you.

## Why I built this

I use more than one AI agent, and every switch meant days of prompting and copy-pasting context between agents. I also repeatedly had to re-explain things to the new agents, and correct new agents in the way I like things done. I wanted that context to be mine, in my own storage, ready for whichever agent comes next, or for use by multiple agents. That way, I can easily make use of new exciting features, the best priced products, and even coordinate tasks between agents to optimise (free) token usage. In case one agent goes down, I can just continue the work with the next straight away.

## What happens, step by step

- Your agent asks a short series of click-through questions, speeding things up with recommended answers marked.
- You draft your pack with your agent in the chat; the agent checks what's sensitive, helps you secure your storage where you want it, and only then saves the pack there.
- Security is baked in: agents are instructed never to store passwords, codes, keys or other secrets. Ordinary working details, such as account names and phone numbers, travel with your pack so a new agent isn't half-blind. For truly sensitive things, such as bank details, identity numbers and health information, you choose up front: names only with no values (your agent asks you when it needs one), values stored in a separate file, or decide item by item. Children's names, schools and schedules are left out by default.
- For a move, your current agent provides you with a short handoff to paste into your new agent. It's instructed to check it's the right one, read the pack carefully, prepare your routines (scheduled tasks) and give you a confirmation to paste back. Every message you must copy from one agent to another is given on its own as one simple copyable message. When you say "Go polyagentous", it switches on.
- Want more security depth? The Strict security level adds extra checks. The full specification is in [SKILL.md](SKILL.md), [references](references/) and [templates](templates/).

## What it reads, writes and never does

- **Reads:** only your polyagentous pack folder, and sources you name one at a time in chat.
- **Writes:** your pack, in cloud storage you own and choose, and local copies on your agent's platform (mirrors of the pack's skills, workflows and preferences; the pack copy stays the original, and drift between them is checked at handover and at refresh, never silently overwritten). Nothing is written before you approve the draft.
- **Never:** polyagentous itself never receives your data; agents are instructed never to store secrets (passwords, codes, keys) in the pack. Your agents and storage provider process what they read. There is no new account and no polyagentous service holding your data.

## Common questions

**How do I move from ChatGPT to Claude without starting over?**
The same way you move between any assistants — ChatGPT, Claude, Gemini, Grok or another agent. Paste the polyagentous start message into the AI you use today. It builds a portable pack of your context, rules, working preferences and lessons, routines and your own skills and workflows in your own cloud storage, then hands it to your new agent with a safety check and a rollback if you change your mind.

**Can I share context between ChatGPT, Gemini and Grok, or transfer preferences between AI assistants?**
Yes. Run multiple AI agents with shared context: several agents can share the same pack, with one owner agreed per area, routine and connection, so nothing runs twice. You start with one extra agent and add more gradually.

**Why not just use a built-in memory import?**
A built-in import, where one exists, moves a snapshot into that vendor's account — and snapshots go stale. polyagentous keeps the pack in storage you own, keeps it up to date as your context evolves, carries routines and your own skills and workflows as well as memory, and works across several agents side by side — with no new account and no service holding your data.

**How do I back up what my AI knows about me, or avoid AI memory lock-in?**
Choose "Pack only": your current agent builds your pack in your own cloud storage and keeps it up to date, ready for whichever agent comes next.

**Can I undo a move, audit stale memory, or copy my pack out?**
Yes: rollback/undo a move is part of the flow, refreshes audit stale or outdated AI memory (add/delete/edit), sensitive data can stay names only with no values, and the pack is plain Markdown with an AGENTS.md entry file you can copy out. Need live shared editing or semantic search? A shared drive/memory service may fit better; polyagentous is handover and ownership in storage you already own.

**Is polyagentous another AI assistant or platform?**
No. It is a free, open-source set of instructions your existing agents follow. There is no new account and no new home to move into; your pack lives in storage you own.

## Disclaimer

Your agents, their platforms and your storage provider can read your pack, like any file you give them. polyagentous itself never receives your data. You're responsible for the security of your accounts. Provided as is. Text and skill files, including this README, SECURITY.md, RELEASING.md and the copy-and-paste parts: [CC BY 4.0](LICENSE). Everything in tools/ and .github/: [MIT](LICENSE-CODE).

## Limits

polyagentous is a set of instructions your agents follow, not software that enforces them, so how well it works depends on your chosen agent(s). A few protections are enforced by the platform: access limited to the pack folder, recommended wherever the provider allows it, and the platform asking you before it sends something outside. The rest relies on your agent(s) following instructions. A platform with neither is a weaker setup, not supported for the 'Strict' security option. polyagentous can't stop someone with access to your storage from changing your pack, and it can't guarantee a routine runs exactly once during a move. A fake copy of the skill, or a dishonest agent, can lie about what it loaded. Every agent with access to your pack can read all of it. An agent refuses any commit missing from the release list on main, so removing an entry withdraws that version. It is your responsibility to keep your storage account secure, and check what your agents do. Use polyagentous at your own risk: keep backups of anything important, and do not rely on it as your only copy or only safeguard.

## Official source

This repository, github.com/polyagentous/polyagentous, is the only official source. The shareable front door is [polyagentous.github.io](https://polyagentous.github.io/): choose your scenario there, copy the start message, and share that link with others; check you land on this official source before copying. Forks aren't official, and polyagentous isn't affiliated with any AI platform or storage provider. The start prompt is pinned to one release, so a later change only reaches your agent through a newer start prompt. No one working on this project needs your pack contents, or will ever ask for them.

## Contributing

Something didn't work, or have an idea? Open an issue with one of the two forms. Never include pack contents, chat screenshots or account details. To report a security problem privately, see [SECURITY.md](SECURITY.md).

<details>
<summary>Later: not in this first version, but on the list</summary>

- Platform-specific memory exports and ready-made platform notes
- Agent-to-agent protocols (A2A)
- More languages
- A handover-time benchmark
- Changelog pruning
- A custom ping channel
- Handovers started by an agent that doesn't maintain the pack
- Moving areas looked after by an agent on another platform, or one your current agent can't coordinate
- Moving areas from several owners at once
- Area-scoped packs, so an agent only sees the areas it needs
- A formal handover state machine beyond the plain states and outcomes in v1
- Preparing drafts while the user is away (unattended mode)
- Platform-specific connector preflight and storage adapters

</details>
