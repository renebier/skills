---
name: ketchup
description: Catch the user up in plain words on what changed since their last message, and list every decision waiting on them with a recommendation. Use for /ketchup, "catch me up", "what happened", or after a swarm or a long run.
disable-model-invocation: true
---

# Ketchup

Catch the user up on what changed since the last message they wrote. Help them understand each change, then lay out every decision waiting on them so they can decide from your reply alone. Assume they remember their last message and nothing after it.

Keep this turn read-only. Do not change code, start jobs or post anything.

## Gather

Collect your own work since that message, subagent reports and messages from others. Check the current state of each branch, test run or agent the chat touched. Check every number you will show.

A decision item is something only the user can do: a product choice, an approval, an action that cannot be undone, or access you lack. Work you can still do yourself is not a decision item. Never make one up.

## Write

1. Open with one sentence that names what waits on the user, or says nothing does.
2. What happened, in under 100 words. One short line per thing the user asked for: the result, and whether it is done, running, failed or unchecked. Write it the way you would say it out loud: "Search was slow from a missing index", not "Search: done".
3. Leave out hashes, paths, commands and test counts unless the user needs them to act.
4. The decision items. For each, give the call, your recommendation, what it changes for the user, the evidence and the risk. Give the risk even when it is low.
5. One line naming work you can still do yourself.

Draw a small Mermaid diagram when a picture explains a change faster than words. Use at most six boxes with at most eight words each. Never draw a status list.

Write through the unslop skill (`../unslop/SKILL.md`). Plain words, short sentences, no jargon.
