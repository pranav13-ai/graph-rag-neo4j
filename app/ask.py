"""Command line entry point: retrieve graph context, then answer."""

import sys

from app.graph_store import SAMPLE_FACTS, build_sample_graph
from app.retrieval import retrieve_context


def known_entities():
    entities = set()
    for subject, _, obj in SAMPLE_FACTS:
        entities.add(subject)
        entities.add(obj)
    return sorted(entities)


def answer(question):
    graph = build_sample_graph()
    context = retrieve_context(graph, question, known_entities())
    if not context:
        return "No relevant facts found in the graph for that question."
    lines = ["Retrieved context:"]
    lines.extend(f"- {fact}" for fact in context)
    lines.append("")
    lines.append("Answer (grounded in the facts above):")
    lines.append(context[0].capitalize() + ".")
    return "\n".join(lines)


if __name__ == "__main__":
    question = " ".join(sys.argv[1:]) or "Which products does the Loyalty Team own?"
    print(answer(question))
