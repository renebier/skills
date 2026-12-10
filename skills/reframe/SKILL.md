---
name: reframe
description: Teach the expert terms for what the user is building, borrow terms from fields that solved the same problem, then rewrite the user's description with them. Use for /reframe, or when an idea or prompt feels vague.
disable-model-invocation: true
---

# Reframe

Teach the user the expert words for what they are building. Start from their own files, code and description.

If the description could name more than one problem, list the two or three problems it could be. Give each its one naming term and the sign that tells it apart. Then teach the words for the most likely one and say why you picked it.

1. Give 8 to 12 terms, ranked by how much each would change what gets built. For each term give:
   - the word and its meaning in one plain sentence,
   - the part of the user's description it names,
   - one real project, paper or system that uses it this way, with a link,
   - what it lets the user ask an agent for.
2. Pick two or three neighboring fields that solved the same shape of problem under other names. For each, say what carries over, where the analogy breaks, and which terms come back.
3. Name what the user did not mention but should care about.
4. Rewrite the user's description with the new words.

Open every link and confirm it uses the term this way. Cut any citation you cannot confirm. Write through the unslop skill (`../unslop/SKILL.md`).
