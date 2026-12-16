# Agent Evaluation

**Exam skill:** Monitor deployed agents, evaluate behavior, and perform error analysis.

## Core concept

An agent can give a well-written answer and still be wrong in how it got there: it picked the wrong tool, passed bad arguments, ignored its instructions, or answered without evidence. Evaluate the **path** as well as the **answer**.

| Level | Question | Example evaluators |
|---|---|---|
| System (final outcome) | Did the agent do the job, within its rules? | Task Completion, Task Adherence |
| Process (each step) | Were the tool calls right, and did they succeed? | Tool Call Accuracy, Tool Selection, Tool Input Accuracy, Tool Call Success |
| Response quality | Is the answer relevant and supported? | Relevance, Groundedness |
| Safety | Is the content harmful? | Hate, violence, sexual, self-harm |

Some agent evaluators are in preview. Check the status before relying on one in a release gate.

## What each approach covers

| Approach | What it tells you | What it misses on its own |
|---|---|---|
| Text similarity or fluency | How the answer reads | Tool use, instructions, safety |
| Content safety filtering | Whether content is harmful | Whether the agent did the right thing |
| Tracing and monitoring | What happened at run time | A pass or fail verdict before release |
| Cloud evaluation run (Foundry SDK) | Scores for a test dataset, repeatable in CI/CD | Cases your dataset does not include |

## The release gate pattern

```text
Change to prompt, model, or tool
        ↓
CI pipeline runs the agent on a test dataset
        ↓
Evaluators score the path and the answer
        ↓
Meets thresholds? → deploy    Below? → block
```

It works like unit tests in ordinary software, with one difference: model output varies between runs, so you gate on score thresholds instead of exact matches.

A useful test case records the query, the tool you expect the agent to call, and what a correct answer must contain. Include requests the agent should refuse.

## Memory trick

**Path, answer, safety.** Check how it got there, what it said, and whether it is safe to say.

## Sources

Last verified: 2026-12-16

- [Agent evaluators](https://learn.microsoft.com/azure/foundry/concepts/evaluation-evaluators/agent-evaluators)
- [Run evaluations in the cloud](https://learn.microsoft.com/en-us/azure/foundry/how-to/develop/cloud-evaluation)
- [Evaluation GitHub Action](https://learn.microsoft.com/azure/ai-foundry/how-to/evaluation-github-action)
