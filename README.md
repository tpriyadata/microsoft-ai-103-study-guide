# Microsoft AI-103 Study Guide: Azure AI Apps and Agents Developer

[![Exam info](https://img.shields.io/badge/Exam%20Info-1F6FEB?style=for-the-badge)](#-exam-at-a-glance)
[![Exam blueprint](https://img.shields.io/badge/Blueprint-8250DF?style=for-the-badge)](#-exam-blueprint--progress-tracker)
[![Study materials](https://img.shields.io/badge/Study%20Materials-2DA44E?style=for-the-badge)](#%EF%B8%8F-study-materials-in-this-repo)
[![Exam gotchas](https://img.shields.io/badge/Gotchas-BF8700?style=for-the-badge)](#%EF%B8%8F-known-exam-gotchas)
[![Study resources](https://img.shields.io/badge/Resources-0F7B7B?style=for-the-badge)](#-key-study-resources)

[![Microsoft Learn study guide](https://img.shields.io/badge/Microsoft%20Learn-Study%20Guide-0078D4?style=for-the-badge)](https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/ai-103)
[![Microsoft Learn certification page](https://img.shields.io/badge/Microsoft%20Learn-Certification-005A9E?style=for-the-badge)](https://learn.microsoft.com/en-us/credentials/certifications/azure-ai-apps-and-agents-developer-associate/)
[![Microsoft practice assessments](https://img.shields.io/badge/Microsoft%20Learn-Practice%20Assessments-107C10?style=for-the-badge)](https://learn.microsoft.com/en-us/credentials/certifications/practice-assessments-for-microsoft-certifications)

Open-source study repository for **Exam AI-103: Developing AI Apps and Agents on Azure**. It includes topic notes, decision frameworks, and scenario-based practice questions, organized by the official Skills Measured outline.

> Aligned to the official Skills Measured outline (updated April 16, 2026). Verify against the [official study guide](https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/ai-103) before relying on any domain weight or topic below — Microsoft revises beta exams frequently.

---

## 🧭 Exam at a Glance

| Item | Detail |
|---|---|
| Exam | AI-103: Developing AI Apps and Agents on Azure |
| Certification | Azure AI Apps and Agents Developer Associate |
| Duration | 120 minutes |
| Questions | ~50 scored (MCQ, multi-select, code completion, case studies, yes/no scenario sets) |
| Passing score | 700 / 1000 (scaled) |
| Primary platform | Microsoft Foundry (projects, model deployments, agents, Foundry Tools) |

---

## 📊 Exam Blueprint & Progress Tracker

### Domain 1: Plan and Manage an Azure AI Solution (25–30%)
- [ ] Choose the appropriate Foundry services for generative AI and agents
  - [ ] Select models per task: LLMs, small language models, multimodal models, Foundry Tools
  - [ ] Select services for generation, grounding, vector search, agent workflows, multimodal processing
  - [ ] Choose retrieval and indexing methods
  - [ ] Choose memory, tool, and knowledge integration services for agents
- [ ] Set up AI solutions in Foundry
  - [ ] Design Azure infrastructure for AI apps and agent-based solutions
  - [ ] Choose deployment options; configure model and agent deployments
  - [ ] Integrate Foundry projects with CI/CD pipelines
- [ ] Manage, monitor, and secure AI systems
  - [ ] Manage quotas, scaling, rate limits, and cost
  - [ ] Monitor model performance, drift, safety events, grounding quality
  - [ ] Monitor ingestion quality, search index health, relevance
  - [ ] Configure security: managed identity, private networking, keyless credentials, role policies
- [ ] Implement responsible AI across generative and agentic systems
  - [ ] Safety filters, guardrails, risk detection, content moderation
  - [ ] Evaluators, safety evaluations, explanation tooling
  - [ ] Auditing via tracing (OpenTelemetry-based), provenance metadata, approval workflows
  - [ ] Govern agent behavior: oversight modes, constraints, tool-access controls

### Domain 2: Implement Generative AI and Agentic Solutions (30–35%)
- [ ] Build generative applications by using Foundry
  - [ ] Deploy and consume LLMs, small models, code models, multimodal models
  - [ ] Implement RAG in an application
  - [ ] Design workflows, tool-augmented flows, multistep reasoning pipelines
  - [ ] Evaluate models and apps: fabrications, relevance, quality, safety
  - [ ] Integrate via Foundry SDKs and connectors; connect an app to a Foundry project
- [ ] Build agents by using Foundry
  - [ ] Define agent roles, goals, conversation tracking, tool schemas
  - [ ] Integrate retrieval, function calling, conversation memory
  - [ ] Integrate tools: APIs, knowledge stores, search, Content Understanding, custom functions
  - [ ] Implement orchestrated multi-agent solutions (Multi-Agent Workflows; Connected Agents is classic)
  - [ ] Build autonomous / semi-autonomous workflows with safeguards and approval controls
  - [ ] Monitor deployed agents, evaluate behavior, perform error analysis
- [ ] Optimize and operationalize generative AI systems
  - [ ] Prompt engineering and model parameter tuning
  - [ ] Model reflection, chain-of-thought evaluations, self-critique loops
  - [ ] Observability: tracing, token analytics, safety signals, latency breakdowns
  - [ ] Orchestrate multiple models, flows, or hybrid LLM + rules engines

### Domain 3: Implement Computer Vision Solutions (10–15%)
- [ ] Image and video generation
  - [ ] Generate images and videos from text prompts and reference media
  - [ ] Image editing: inpainting, mask-based edits, prompt-driven modifications
  - [ ] Edit generated videos; apply platform generation/editing controls
- [ ] Multimodal understanding workflows
  - [ ] Analyze visual context with multimodal models
  - [ ] Concise/detailed captions for single or multiple images
  - [ ] Visual question answering grounded in image evidence
  - [ ] Alt-text and extended descriptions aligned to accessibility guidelines
  - [ ] Azure Content Understanding for visual characteristics and video segment analysis
  - [ ] Single-task vs. pro-mode Content Understanding pipelines
  - [ ] Identify objects, components, or regions in images/video
- [ ] Responsible AI for multimodal content
  - [ ] Classify unsafe or disallowed visual content
  - [ ] Detect indirect prompt injection via embedded text in images
  - [ ] Enforce visual policy: watermarks, prohibited symbols, brand usage, inappropriate content

### Domain 4: Implement Text Analysis Solutions (10–15%)
- [ ] Language model text analysis
  - [ ] Extract entities, topics, summaries, structured JSON via generative prompting and Foundry Tools
  - [ ] Detect sentiment, tone, safety issues, sensitive content
  - [ ] Translate text with Azure Translator or LLM-powered flows
  - [ ] Customize outputs for domain tasks (compliance summarization, domain extraction)
- [ ] Speech solutions
  - [ ] Speech-to-text and text-to-speech for agentic interactions
  - [ ] Speech as an agent modality, including custom speech models
  - [ ] Multimodal reasoning from audio inputs
  - [ ] Speech translation via language models and Foundry Tools

### Domain 5: Implement Information Extraction Solutions (10–15%)
- [ ] Retrieval and grounding pipelines
  - [ ] Ingest and index documents, images, audio, video
  - [ ] Configure semantic, hybrid, and vector search for grounding
  - [ ] Enrichment via custom or built-in skills (text, images, layout)
  - [ ] RAG ingestion flow, including OCR
  - [ ] Connect retrieval pipelines to workflows and agent tools
- [ ] Extract content from documents
  - [ ] Multimodal pipelines combining OCR, layout analysis, field extraction
  - [ ] Clean, grounded representations for agents and RAG via Content Understanding
  - [ ] Content Understanding analyzers producing structured or markdown output

---

## 💳 Running the Code Examples

This repo contains study notes and no keys or endpoints. To run a code example, use your own Azure subscription, resources and credentials. Any charges go to your subscription, so set a budget alert and delete resources you no longer need.

---

## 🗂️ Study Materials in This Repo

| Domain | Topic notes | Decision framework | Practice questions |
|---|---|---|---|
| 1. Plan and manage | [4 topics](topics/domain-1-plan-manage) | [Infrastructure design](frameworks/infra-design-decision-framework.md) | [Infrastructure design (10)](mock-tests/infra-design-quiz.md) |
| 2. Generative AI and agents | [6 topics](topics/domain-2-generative-agentic) | [Model selection](frameworks/model-selection-decision-framework.md) | [Model selection (10)](mock-tests/model-selection-quiz.md), [hard mode (20)](mock-tests/model-selection-quiz-hardmode.md) |
| 3. Computer vision | [4 topics](topics/domain-3-computer-vision) | Not yet written | Not yet written |
| 4. Text analysis | [3 topics](topics/domain-4-text-analysis) | Not yet written | Not yet written |
| 5. Information extraction | [2 topics](topics/domain-5-information-extraction) | Not yet written | Not yet written |

---

## ⚠️ Known Exam Gotchas
- **Content Understanding pro mode** is preview-only and document-only — not GA.
- **Prompt Shields**: know the *annotate* vs. *block* distinction.
- **Image editing**: inpainting is signaled by mask/region language, not plain generation; `gpt-image-1` returns base64, not a URL.
- **Terminology**: "Manager-Worker orchestration" is not a Microsoft term. Use *Multi-Agent Workflows*. *Connected Agents* is a classic feature and is deprecated. Treat non-official aggregated sources with caution.
- **Document Intelligence vs. Content Understanding**: know which service the scenario is actually describing.

---

## 🏗️ Reference Architectures

- [Microsoft Foundry](https://azure.microsoft.com/en-us/products/ai-foundry)
- [Azure AI Search](https://azure.microsoft.com/en-us/products/ai-services/ai-search)
- [Retrieval-augmented generation](https://learn.microsoft.com/en-us/azure/foundry/concepts/retrieval-augmented-generation)

---

## 📚 Key Study Resources
- [Official AI-103 Certification Page](https://learn.microsoft.com/en-us/credentials/certifications/azure-ai-apps-and-agents-developer-associate/)
- [Official AI-103 Study Guide (Skills Measured)](https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/ai-103)
- [AI-103 Practice Assessment on AI Skills Navigator](https://aka.ms/AI103-PA) and [Microsoft Practice Assessments](https://learn.microsoft.com/en-us/credentials/certifications/practice-assessments-for-microsoft-certifications)
- [Official Exam Sandbox](https://learn.microsoft.com/en-us/credentials/certifications/azure-ai-apps-and-agents-developer-associate/#exam-prepare-options)
- [AI-103T00 Course](https://learn.microsoft.com/en-us/training/courses/ai-103t00)

---

## ⚖️ Disclaimer & Legal Notice

### 1. No Affiliation with Microsoft
This repository is an independent study project developed for educational and portfolio demonstration purposes. It is **not** affiliated with, endorsed by, sponsored by, or associated with Microsoft Corporation. "Microsoft", "Azure", and "AI-103" are trademarks of the Microsoft group of companies.

### 2. Educational Use Only
This repository aligns with the topics covered in the official [Study guide for Exam AI-103](https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/ai-103). Use of this material does not guarantee a passing score on any official certification assessment.

### 3. Limitation of Liability
This software is provided "as-is" under the [MIT License](LICENSE). In no event shall the authors or copyright holders be liable for any claims, damages, or liabilities arising from the use of this material, including but not limited to local execution errors, downstream cloud configuration issues, or modifications made by third parties.

## 👤 Author

**Tamil Priya Balaji** 


