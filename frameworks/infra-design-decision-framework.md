# AI-103 Decision Framework — Azure AI Infrastructure Design

Belongs to: [../topics/domain-1-plan-manage/infra-design.md](../topics/domain-1-plan-manage/infra-design.md)

## Decision tree

1. **How much separation do the teams need?**
   → Shared models, connections and governance: **one Foundry resource, one project per team or use case**.
   → Autonomy, separate governance or cost tracking per business group: **a separate Foundry resource per group**.
   → No shared quota at all: **separate subscriptions**, because quota is assigned to the subscription.

2. **Does the scenario mention data residency, "must not be publicly accessible," regulated industry compliance, or VNet requirements?**
   → Yes: **Private endpoint / VNet injection**, managed identity, keyless credentials.
   → No: Public endpoint is acceptable — pick it for simplicity/speed unless told otherwise.

3. **Is traffic described as steady/high-volume/production-critical, with cost predictability required?**
   → Yes: **Provisioned throughput** (reserved capacity).
   → No (bursty, variable, early-stage, or unpredictable): **Serverless / pay-per-token deployment**.

4. **Does the scenario mention CI/CD, automated promotion between environments, or repeatable deployments across dev/test/prod?**
   → Yes: This crosses into **Foundry + CI/CD integration** (a separate topic) — infra design should still separate environments (e.g., dev vs. prod projects/resources) to support it.

## Most important exam trick

Separate the three things a scenario can ask you to isolate: **work** (project), **governance and cost** (resource), and **quota** (subscription). "Multiple teams" alone does not tell you which one is meant.

If an option mentions a hub, check whether the scenario needs a classic feature such as prompt flow. If not, prefer a Foundry resource with projects.

## Related
- Topic: [../topics/domain-1-plan-manage/infra-design.md](../topics/domain-1-plan-manage/infra-design.md)
- Practice: [../mock-tests/infra-design-quiz.md](../mock-tests/infra-design-quiz.md)

## Sources

Last verified: 2026-12-16

- [Microsoft Foundry architecture](https://learn.microsoft.com/azure/foundry/concepts/architecture)
- [Plan a Foundry rollout](https://learn.microsoft.com/azure/foundry/concepts/planning)
- [Quota management](https://learn.microsoft.com/azure/foundry/how-to/quota)
