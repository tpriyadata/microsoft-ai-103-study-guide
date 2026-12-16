# Extracting Content from Documents

**Exam skill:** Extract content from documents.

## Core concept

Extraction turns a file into something code and models can use. There are three layers, and each adds meaning to the one before.

| Layer | Question it answers | Output |
|---|---|---|
| OCR | What characters are on the page? | Text |
| Layout analysis | How is the page organized? | Headings, paragraphs, tables, reading order |
| Field extraction | What is the invoice total? | Named, typed values |

A multimodal pipeline combines them.

## Content Understanding

An **analyzer** defines what to extract. Use a prebuilt one, or define your own with a field schema.

| You need | Ask for |
|---|---|
| Clean text for RAG or an agent | Markdown, for example from `prebuilt-documentSearch` |
| Values for a database or workflow | Structured fields, for example from `prebuilt-invoice` or a custom analyzer |

Fields can carry a confidence score and a location in the source. Use them: send low-confidence values to a person instead of writing them straight to a system.

## Choosing a tool

| Scenario | Think |
|---|---|
| Only the text from a photo of a sign | OCR |
| Forms or invoices with stable field names, deterministic extraction | Document Intelligence |
| Fields that must be inferred or generated, or mixed media (documents, images, audio, video) | Content Understanding |
| Open-ended questions about a document | RAG: extract to Markdown, then retrieve and generate |

## Code pattern: document to Markdown and fields

```python
from azure.ai.contentunderstanding import ContentUnderstandingClient
from azure.ai.contentunderstanding.models import AnalysisInput
from azure.identity import DefaultAzureCredential

client = ContentUnderstandingClient(endpoint, DefaultAzureCredential())

poller = client.begin_analyze(              # long-running operation
    analyzer_id="prebuilt-invoice",
    inputs=[AnalysisInput(url=file_url)],
)
result = poller.result()                    # wait for it to finish

document = result.contents[0]
print(document.markdown)                    # for RAG or an agent
for name, field in document.fields.items():
    print(name, field.value, field.confidence)   # for systems
```

The shape to remember: **client → `begin_analyze` → `poller.result()` → `contents`**. Prebuilt analyzers need model deployments configured on the resource first.

## Memory trick

**Read, arrange, name.** OCR reads, layout arranges, field extraction names.

## Sources

Last verified: 2026-12-16

- [Content Understanding Python library](https://learn.microsoft.com/en-us/python/api/overview/azure/ai-contentunderstanding-readme?view=azure-python)
- [Official AI-103 study guide](https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/ai-103)
