from src.core.llm.explainer import LLMExplainer
from src.core.contracts.types import VerdictResult

def test_safety_layer():
    explainer = LLMExplainer()
    
    # Verdict is FAILED
    verdict_fail = VerdictResult(is_allowed=False, reason="FAIL: Width 850 < 900")
    
    # Case 1: Contradictory explanation (Too positive)
    parsed_fail = explainer._parse_response("EXPLANATION: This fully complies with all rules.\nRECOMMENDATION: None.")
    is_bad = explainer._is_contradictory(parsed_fail["explanation"], verdict_fail.is_allowed)
    print(f"FAILED Verdict + Positive Explanation -> Contradictory: {is_bad}")

    # Case 2: Aligned explanation
    parsed_fail_ok = explainer._parse_response("EXPLANATION: This does not meet the requirements.\nRECOMMENDATION: Fix it.")
    is_bad_ok = explainer._is_contradictory(parsed_fail_ok["explanation"], verdict_fail.is_allowed)
    print(f"FAILED Verdict + Negative Explanation -> Contradictory: {is_bad_ok}")

    # Verdict is PASSED
    verdict_pass = VerdictResult(is_allowed=True, reason="PASSED: Width 1000 >= 900")

    # Case 3: Contradictory explanation (Too negative)
    parsed_pass = explainer._parse_response("EXPLANATION: This fails to meet the standards.\nRECOMMENDATION: Fix it.")
    is_bad_pass = explainer._is_contradictory(parsed_pass["explanation"], verdict_pass.is_allowed)
    print(f"PASSED Verdict + Negative Explanation -> Contradictory: {is_bad_pass}")

if __name__ == "__main__":
    test_safety_layer()
