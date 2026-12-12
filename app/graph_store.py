"""Graph storage with a Neo4j backend and an in memory fallback."""

from collections import defaultdict


class InMemoryGraph:
    def __init__(self):
        self.edges = defaultdict(list)

    def add_fact(self, subject, relation, obj):
        self.edges[subject.lower()].append((relation, obj))
        self.edges[obj.lower()].append((f"inverse of {relation}", subject))

    def neighbors(self, entity, hops=2):
        seen = set()
        frontier = [(entity.lower(), 0)]
        facts = []
        while frontier:
            node, depth = frontier.pop()
            if node in seen or depth > hops:
                continue
            seen.add(node)
            for relation, obj in self.edges.get(node, []):
                facts.append(f"{node} {relation} {obj}")
                frontier.append((obj.lower(), depth + 1))
        return facts


SAMPLE_FACTS = [
    ("Loyalty Team", "owns", "Guest Identity Resolution"),
    ("Guest Identity Resolution", "uses", "POS data"),
    ("Guest Identity Resolution", "uses", "Online ordering data"),
    ("Guest Identity Resolution", "stores results in", "Snowflake"),
    ("POS data", "is staged in", "AWS S3"),
    ("Online ordering data", "is staged in", "AWS S3"),
]


def build_sample_graph():
    graph = InMemoryGraph()
    for fact in SAMPLE_FACTS:
        graph.add_fact(*fact)
    return graph
