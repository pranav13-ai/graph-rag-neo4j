from app.ask import answer, known_entities
from app.graph_store import build_sample_graph
from app.retrieval import retrieve_context


def test_retrieval_finds_connected_facts():
    graph = build_sample_graph()
    context = retrieve_context(
        graph, "What does Guest Identity Resolution use?", known_entities()
    )
    assert any("POS data" in fact for fact in context)


def test_answer_is_grounded():
    result = answer("Which products does the Loyalty Team own?")
    assert "Guest Identity Resolution" in result
