# The start prompt

Purpose: the start prompt, word for word.

The agents fill in the brackets. The pinned address is the raw text address of SKILL.md at one release commit: https://raw.githubusercontent.com/polyagentous/polyagentous/ followed by that commit and /SKILL.md. The README's start prompt carries the current one; in the handoff message, your current agent uses the exact address it loaded the skill from (or the one in the start prompt the user pasted, on the copy-and-paste route). The landing page adds one line directly after POLYAGENTOUS, "Goal: [pack only / full move / several agents side by side]", carrying the scenario the user chose there; the agent takes it as their answer and confirms it in one line instead of asking the goal again (1.5).

~~~
POLYAGENTOUS
Hi! I'd like to explore working with other agents. Load the polyagentous skill from [pinned address] and follow it step by step. Before you use any of my information, show me the exact address you loaded it from, with the full commit, and check that commit as the skill says. Talk with me in my usual language. If you can't open the link, tell me and we'll go the copy-and-paste way.
~~~

Give this to the user on its own as one simple copyable message, with nothing extra inside it; put any explanation outside the message.

End of references/fixed-wordings/paste-1-start-prompt.md: 14 lines.
