# Mock Test — Azure AI Infrastructure Design

10 questions | Target: Microsoft-style scenario reasoning
Belongs to: [../topics/domain-1-plan-manage/infra-design.md](../topics/domain-1-plan-manage/infra-design.md)
Framework used: [../frameworks/infra-design-decision-framework.md](../frameworks/infra-design-decision-framework.md)

---

## Q1
Five departments build separate agents. They must share model deployments and an Azure AI Search connection under central governance, while each keeps its own agents and files.
- A. One Foundry resource with a project for each department
- B. Five Foundry resources, each with its own deployments
- C. One project shared by all five departments
- D. A Foundry resource in a different region for each department

<details><summary>Answer</summary>A. Projects separate the work, while the resource supplies shared deployments, connections and governance.</details>

---

## Q2
A healthcare startup is building one clinical assistant that must not be reachable from the public internet.
- A. A public endpoint with an API key
- B. A public endpoint with content filtering
- C. A private endpoint with public network access disabled
- D. A separate project for the clinical data

<details><summary>Answer</summary>C. Reachability is a network control. Projects and content filters do not change it.</details>

---

## Q3
A retail chatbot has bursty traffic: heavy during sales and close to zero overnight. The company does not want to pay for unused capacity.
- A. Provisioned throughput
- B. A Foundry resource dedicated to the chatbot
- C. On-premises hosting
- D. A standard pay-per-token deployment

<details><summary>Answer</summary>D. Pay-per-token suits variable load. Provisioned throughput reserves capacity that would sit idle.</details>

---

## Q4
A financial services agent has steady, high-volume traffic and needs predictable throughput with low latency variation.
- A. A standard pay-per-token deployment
- B. A provisioned throughput deployment
- C. A batch deployment
- D. A developer deployment

<details><summary>Answer</summary>B. Provisioned deployments reserve capacity. Batch is asynchronous, and developer deployments are for evaluating fine-tuned models.</details>

---

## Q5
One team must be certain that no other team can consume the model quota it depends on.
- A. A separate project in a shared Foundry resource
- B. A separate subscription for the team
- C. A separate agent in the same project
- D. A tag on the team's resources

<details><summary>Answer</summary>B. Quota is assigned to the subscription. A project alone does not isolate it.</details>

---

## Q6
An Azure AI Search connection should be defined once and reused by several projects.
- A. Create the connection separately in each project
- B. Hardcode the endpoint and key in each application
- C. Create the connection at the Foundry resource level
- D. Copy the search index into each project

<details><summary>Answer</summary>C. A resource-level connection is available to its projects.</details>

---

## Q7
A regulated workload must not send data over the public internet and must not store secrets.
- A. A public endpoint with API key authentication
- B. A public endpoint with managed identity
- C. A private endpoint with connection strings in code
- D. A private endpoint with managed identity

<details><summary>Answer</summary>D. The private endpoint covers the network requirement, and managed identity removes stored secrets.</details>

---

## Q8
Several teams share one Foundry resource. One project connects to sensitive data that other projects must not use.
- A. A project-scoped connection for that data source
- B. A resource-level connection shared by all projects
- C. A longer system prompt telling other agents not to use it
- D. A content filter on the model deployment

<details><summary>Answer</summary>A. Scoping the connection to the project keeps other projects from using it. Prompts and content filters are not access controls.</details>

---

## Q9
A startup with no compliance requirements wants the fastest route to a working demo.
- A. A private network with provisioned throughput
- B. A public endpoint, a standard deployment, and one Foundry project
- C. Separate Foundry resources for development, test and production
- D. A hub-based project with managed compute

<details><summary>Answer</summary>B. With no stated constraints, choose the simplest setup.</details>

---

## Q10
**Exam trap.** Two business groups need independent governance and cost tracking. Each group runs several use cases.
- A. One project shared by both groups
- B. One Foundry resource with one project per use case
- C. One hub shared by both groups
- D. A Foundry resource per group, with a project per use case

<details><summary>Answer</summary>D. Independence is needed between groups, so use a resource for each. Projects then separate the use cases inside a group.</details>

---

## Sources

Last verified: 2026-12-16

- [Microsoft Foundry architecture](https://learn.microsoft.com/azure/foundry/concepts/architecture)
- [Plan a Foundry rollout](https://learn.microsoft.com/azure/foundry/concepts/planning)
- [Quota management](https://learn.microsoft.com/azure/foundry/how-to/quota)
