# Retrieval and Grounding Pipelines

**Exam skill:** Build retrieval and grounding pipelines.

## Core concept

A model can only ground an answer in what retrieval hands it. There are two separate paths, and most problems belong to one of them.

```text
Indexing (before any question):  source → extract (OCR, layout) → chunk → enrich / embed → index
Query (for every question):      question → search → rank → top chunks → model → cited answer
```

If the text is not in the index, fix the indexing path. If it is in the index but not returned, fix the query path.

## Choosing a search mode

| Mode | Matches on | Use when | Weak at |
|---|---|---|---|
| Keyword (full text) | Terms | Product codes, names, exact phrases | Different wording |
| Vector | Meaning, through embeddings | Paraphrased questions | Exact identifiers |
| Hybrid | Both, merged with Reciprocal Rank Fusion (RRF) | A good default for RAG | Needs text and vector fields |
| Semantic ranker | Re-ranks text results by meaning | The right chunk is found but ranked low | Cannot add documents the search missed |

Semantic ranking is a second pass, not a kind of vector search. RRF scores are small by design, so do not compare them with vector similarity scores.

## Enrichment skills

An indexer runs a **skillset** to transform content while it is being indexed.

| Need | Skill |
|---|---|
| Read text in images or scans | OCR |
| Keep document structure when chunking | Azure Content Understanding, or Document Layout |
| Create vectors | Embedding skill |
| Run your own logic or model | Custom Web API skill |

## Connecting retrieval to an agent

| Option | Use when |
|---|---|
| Azure AI Search tool | The agent queries one index |
| Foundry IQ knowledge base | Several sources, or agentic retrieval that splits a question into subqueries. The agent calls it through MCP |

## Code pattern: hybrid query with semantic ranking

```python
from azure.identity import DefaultAzureCredential
from azure.search.documents import SearchClient
from azure.search.documents.models import VectorizableTextQuery

client = SearchClient(endpoint, "docs-index", DefaultAzureCredential())

results = client.search(
    search_text=question,                       # keyword side
    vector_queries=[VectorizableTextQuery(      # vector side; needs a vectorizer on the index
        text=question, k_nearest_neighbors=50, fields="contentVector")],
    query_type="semantic",                      # semantic re-ranking
    semantic_configuration_name="default",
    select=["title", "content"],
    top=5,
)

for r in results:
    print(r["title"], r["@search.reranker_score"])
```

Read it as three decisions: `search_text` turns on keyword search, `vector_queries` turns on vector search, and `query_type` turns on semantic ranking. The index, field and configuration names are examples.

## Memory trick

**Find wide, then rank well.** Hybrid finds candidates; the semantic ranker orders them.

## Sources

Last verified: 2026-12-16

- [Hybrid search queries](https://learn.microsoft.com/en-us/azure/search/hybrid-search-how-to-query)
- [Skills used during indexing](https://learn.microsoft.com/azure/search/cognitive-search-predefined-skills)
- [Azure AI Search tool for agents](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/ai-search)
- [Connect agents to Foundry IQ](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/foundry-iq-connect)
