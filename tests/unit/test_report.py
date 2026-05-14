import os
import pytest
from src.core.project.context import ProjectContext
from src.core.report.generator import ReportGenerator
from src.core.contracts.types import StructuredResponse

def test_report_generation():
    generator = ReportGenerator(output_dir="test_reports")
    context = ProjectContext(
        project_name="Test Report Project",
        building_type="residential",
        jurisdiction="NBC"
    )
    
    results = [
        StructuredResponse(
            verdict="PASS",
            explanation="Everything is fine.",
            recommendation="Keep going.",
            citations=["NBC Section 1"],
            confidence="High",
            version="NBC"
        ),
        StructuredResponse(
            verdict="FAIL",
            explanation="Too narrow.",
            recommendation="Fix it.",
            citations=["NBC Section 2"],
            confidence="High",
            version="NBC"
        )
    ]
    
    items = ["corridor width 1000mm", "staircase width 800mm"]
    
    filepath = generator.generate(context, results, items)
    
    assert os.path.exists(filepath)
    assert filepath.endswith(".pdf")
    assert os.path.getsize(filepath) > 0
    
    # Cleanup
    # os.remove(filepath)
    # os.rmdir("test_reports")
