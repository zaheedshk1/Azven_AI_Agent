import pytest
from src.core.contracts.types import FinalResponse, VerdictResult
from src.core.output_assembler.assembler import OutputAssembler

def test_assemble_pass():
    assembler = OutputAssembler()
    response = FinalResponse(
        content="Success",
        sources=["Source A", "Source B"],
        verdict=VerdictResult(is_allowed=True, reason="All good"),
        explanation="LLM Explanation",
        recommendation="Proceed",
        metadata={"jurisdiction": "NBC"}
    )
    
    structured = assembler.assemble(response)
    
    assert structured.verdict == "PASS"
    assert structured.explanation == "LLM Explanation"
    assert structured.recommendation == "Proceed"
    assert structured.citations == ["Source A", "Source B"]
    assert structured.confidence == "High"
    assert structured.version == "NBC"

def test_assemble_fail():
    assembler = OutputAssembler()
    response = FinalResponse(
        content="Failure",
        verdict=VerdictResult(is_allowed=False, reason="Too narrow"),
        explanation="LLM Reason",
        metadata={"jurisdiction": "UDCPR"}
    )
    
    structured = assembler.assemble(response)
    
    assert structured.verdict == "FAIL"
    assert structured.explanation == "LLM Reason"
    assert structured.version == "UDCPR"

def test_assemble_insufficient_data():
    assembler = OutputAssembler()
    response = FinalResponse(
        content="Need more info",
        metadata={"status": "needs_info", "jurisdiction": "LOCAL"}
    )
    
    structured = assembler.assemble(response)
    
    assert structured.verdict == "INSUFFICIENT_DATA"
    assert structured.confidence == "Medium"
    assert structured.version == "LOCAL"

def test_to_json():
    assembler = OutputAssembler()
    response = FinalResponse(
        content="Success",
        verdict=VerdictResult(is_allowed=True),
        explanation="Expl",
        recommendation="Rec"
    )
    structured = assembler.assemble(response)
    json_out = assembler.to_json(structured)
    
    import json
    data = json.loads(json_out)
    assert data["verdict"] == "PASS"
    assert data["explanation"] == "Expl"
    assert data["recommendation"] == "Rec"
