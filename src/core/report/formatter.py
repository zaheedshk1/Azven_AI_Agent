from reportlab.lib import colors
from typing import Dict, Any

class ReportFormatter:
    """
    Handles text formatting and visual styling for reports.
    """
    
    @staticmethod
    def get_status_color(verdict: str):
        if verdict == "PASS":
            return colors.green
        elif verdict == "FAIL":
            return colors.red
        return colors.orange # For INSUFFICIENT_DATA or others

    @staticmethod
    def truncate_text(text: str, max_length: int = 150) -> str:
        if len(text) > max_length:
            return text[:max_length] + "..."
        return text

    @staticmethod
    def clean_citation(citations: list) -> str:
        if not citations:
            return "N/A"
        return "; ".join(citations)
