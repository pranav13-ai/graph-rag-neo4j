# Graph Based Retrieval Augmented Generation

A question answering application that retrieves context from a Neo4j knowledge graph before generating a grounded answer with a large language model. Graph retrieval keeps related entities together, which plain text search often splits apart.

## Architecture

```
User question
    |
    v
Entity extraction -> Neo4j graph traversal -> Ranked context
                                                  |
                                                  v
                                      LLM answer with citations
```

## Tech stack

- Python
- Neo4j graph database
- Large language model API (configurable)
- Vector and keyword ranking for context selection

## How it works

1. Documents are split into entities and relationships and loaded into Neo4j.
2. A user question is parsed for entities.
3. The graph is traversed two hops from those entities to collect connected facts.
4. Facts are ranked by relevance and passed to the model as context.
5. The model answers using only the retrieved context and cites the source facts.

## Run locally

```bash
pip install -r requirements.txt
cp .env.example .env   # add your Neo4j and model credentials
python -m app.load_sample_data
python -m app.ask "Which products does the loyalty team own?"
```

Without Neo4j credentials, the app falls back to the bundled in memory sample graph so the retrieval logic can be tested anywhere.

## Tests

```bash
pytest
```

## Author

Pranav Rajendra Patil, MS in Information Technology and Management, UT Dallas, graduating May 2027.
