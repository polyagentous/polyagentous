# polyagentous

Portable Agent Pack: your AI context, ready for any agent. Experimental.

## Your AI knows you. Until you switch.

polyagentous helps you take who you are, your rules, your preferences and your routines with you, in a tidy pack in your own cloud storage. You choose one of three:

- **Pack only:** your current agent builds your pack and keeps it up to date (or updates it whenever you talk, if it can't schedule).
- **Full move:** your pack is built, and your new agent takes over everything that can move in v1 from your current agent and any teammates it coordinates; anything else, such as a teammate that can't be inventoried or coordinated, is named as not moving.
- **Several agents side by side:** your pack is built, the work is split, and your agents share the pack. You start with one extra agent. To add more, paste the start prompt into the agent that maintains your pack; it can hand over the areas it looks after itself or coordinates on the same platform.

## Start here

Any security advisory appears here, at the top of this section; check before you start.

What you need: the AI you use today and any agent you add later, and a place in your cloud storage for your pack, all on accounts you personally own: not provided or controlled by an employer, a school or university, or a client, and not owned by someone else. Then it's a short series of click-through questions.

**Before you copy:** type github.com/sebastiaanbaeck/polyagentous yourself, never through a link someone sent you, and copy the prompt only from that page. A prompt from anywhere else proves nothing, even if its address looks right.

Copy everything in this box and paste it into the AI you use today. Your agent then shows the address it loaded and checks its long code against this project's list of releases. That catches a wrong version or a fork, not a fake copy.

Agents: only start if the user asks.

~~~text
POLYAGENTOUS
Hi! I'd like to explore working with other agents. Load the polyagentous skill from https://raw.githubusercontent.com/sebastiaanbaeck/polyagentous/8581546c6c85b55427d1181a9eab66b99e86c519/SKILL.md and follow it step by step. Before you use any of my information, show me the exact address you loaded it from, with the full commit, and check that commit as the skill says. Talk with me in my usual language. If you can't open the link, tell me and we'll go the copy-and-paste way.
~~~

Can't your AI open links? Use the [copy-and-paste parts](copy-and-paste/) from this same page instead, for a snapshot only: paste them in order, then the start prompt, and compare their checksums with the table there. Your AI must compute the checksums with a tool.

## How it goes

In short: for a pack only, you paste the start prompt and answer a short series of questions; for a full move or several agents, you also paste a handoff into your new agent, paste its confirmation back into your current agent, and say "Go polyagentous".

The diagram below shows the same steps: you (yellow), your current agent (blue) and your new agent (orange).

```mermaid
flowchart TB
  subgraph PO["1. Pack only"]
    direction TB
    P1["You: paste the start prompt<br/>into your current agent"]:::you --> P2["Current: a short series of<br/>click-through questions"]:::cur --> P3["Current: security check,<br/>then your pack is saved"]:::cur --> P4(["Done: pack ready"]):::done
  end
  subgraph FM["2. Full move"]
    direction TB
    F1["You: paste the start prompt<br/>into your current agent"]:::you --> F2["Current: questions, security,<br/>your pack is saved"]:::cur --> F3["You: paste the handoff<br/>into your new agent"]:::you --> F4["New: checks access,<br/>prepares your routines"]:::new --> F5["You: paste the confirmation<br/>back into your current agent"]:::you --> F6["Current: checks it,<br/>pauses what moves"]:::cur --> F7["You: say 'Go polyagentous'<br/>to your new agent"]:::you --> F8(["New: switches on.<br/>Done: move complete"]):::done
  end
  subgraph SS["3. Several agents side by side"]
    direction TB
    S1["You: paste the start prompt<br/>into your current agent"]:::you --> S2["Current: questions, security,<br/>who does what, pack saved"]:::cur --> S3["You: paste the handoff<br/>into your new agent"]:::you --> S4["New: checks access,<br/>prepares its routines"]:::new --> S5["You: paste the confirmation<br/>back into your current agent"]:::you --> S6["Current: checks it,<br/>pauses what moves"]:::cur --> S7["You: say 'Go polyagentous'<br/>to your new agent"]:::you --> S8(["New: switches on.<br/>Done: your agents share your pack"]):::done
  end
  PO ~~~ FM ~~~ SS
  classDef cur fill:#e8f0fe,stroke:#4a6fa5
  classDef new fill:#fdf0e6,stroke:#c07a3a
  classDef you fill:#fff8d6,stroke:#b39b2a
  classDef done fill:#e6f4ea,stroke:#3c8c5a
```

## Why it matters

What your AI knows about you is spread across chats, settings and memory that you can't easily take with you. Switching, or adding a second agent, usually means starting from scratch. A pack you own changes that.

## Why I built this

I use more than one AI agent, and every switch meant explaining myself all over again: who I am, how I like things done, and what should run when. I wanted that context to be mine, in my own storage, ready for whichever agent comes next.

## How it works

- Your agent asks a short series of click-through questions, with the recommended answer marked.
- It drafts your pack in the chat, checks what's sensitive, helps you secure your storage, and only then saves the pack there.
- Agents are instructed never to store passwords, codes, keys or other secrets, and to keep highly sensitive things, such as bank details, identity numbers and health information, out of the pack: it only says where they're kept. Children's names, schools and schedules are left out by default.
- For a move, you paste a short handoff into your new agent. It's instructed to check it's the right one, read the pack carefully, prepare your routines and give you a confirmation to paste back. When you say "Go polyagentous", it switches on.
- Want more depth? The Strict security level adds extra checks. The full specification is in [SKILL.md](SKILL.md), [references](references/) and [templates](templates/).

## Disclaimer

Your agents, their platforms and your storage provider can read your pack, like any file you give them. polyagentous itself never receives your data. You're responsible for the security of your accounts. Provided as is. Text and skill files, including this README, SECURITY.md, RELEASING.md and the copy-and-paste parts: [CC BY 4.0](LICENSE). Everything in tools/ and .github/: [MIT](LICENSE-CODE).

## Limits

polyagentous is a set of instructions your agents follow, not software that enforces them, so how well it works depends on the agent. A few protections are enforced by the platform: access limited to the pack folder, recommended wherever the provider allows it, and the platform asking you before it sends something outside. The rest relies on the agent following instructions. A platform with neither is a weaker setup, not supported for Strict. It can't stop someone with access to your storage from changing your pack, and it can't guarantee a routine runs exactly once during a move. A fake copy of the skill, or a dishonest agent, can lie about what it loaded. Every agent with access to your pack can read all of it. An agent refuses any commit missing from the release list on main, so removing an entry withdraws that version. Keep your storage account secure, and check what your agents do.

## Official source

This repository, github.com/sebastiaanbaeck/polyagentous, is the only official source. Forks aren't official, and polyagentous isn't affiliated with any AI platform or storage provider. The start prompt is pinned to one release, so a later change only reaches your agent through a newer start prompt. No one working on this project needs your pack contents, or will ask for them.

## Contributing

Something didn't work, or have an idea? Open an issue with one of the two forms. Never include pack contents, chat screenshots or account details. To report a security problem privately, see [SECURITY.md](SECURITY.md).

<details>
<summary>Later: not in this first version, but on the list</summary>

- Platform-specific memory exports and ready-made platform notes
- Agent-to-agent protocols (A2A)
- More languages
- A designed infographic
- A handover-time benchmark
- Changelog pruning
- A custom ping channel
- Handovers started by an agent that doesn't maintain the pack
- Moving areas looked after by an agent on another platform, or one your current agent can't coordinate
- Moving areas from several owners at once
- Area-scoped packs, so an agent only sees the areas it needs

</details>
