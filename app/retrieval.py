"""Entity extraction and context ranking for graph retrieval."""

import re


def extract_entities(question, known_entities):
    lowered = question.lower()
    return [e for e in known_entities if e.lower() in lowered]


def rank_facts(facts, question):
    words = set(re.findall(r"[a-z]+", question.lower()))

    def score(fact):
        score = len(words.intersection(fact.lower().split()))
        return score - 2 if "inverse of" in fact else score

    return sorted(set(facts), key=score, reverse=True)


def retrieve_context(graph, question, known_entities, limit=8):
    facts = []
    for entity in extract_entities(question, known_entities):
        facts.extend(graph.neighbors(entity, hops=2))
    return rank_facts(facts, question)[:limit]
