from src.core.supervisor import route

def test_route():
    assert route({"current_phase": "Intent"}) == "researcher"
    assert route({"current_phase": "Implementation"}) == "coder"
    assert route({"current_phase": "Evaluation"}) == "qa"
    assert route({"current_phase": "Monitoring"}) == "monitor"
