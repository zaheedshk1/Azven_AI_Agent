import json
from typing import List, Dict, Any
from src.knowledge.models.rule_model import RuleModel

class RuleParser:
    """
    Converts raw JSON data into validated RuleModel objects.
    """
    @staticmethod
    def parse_json(data: List[Dict[str, Any]]) -> List[RuleModel]:
        rules = []
        for entry in data:
            try:
                # Pydantic handles validation automatically
                rule = RuleModel(**entry)
                rules.append(rule)
            except Exception as e:
                # In production, we'd log this properly
                print(f"Error parsing rule entry: {e}")
                continue
        return rules

    @staticmethod
    def parse_file(file_path: str) -> List[RuleModel]:
        try:
            with open(file_path, "r") as f:
                data = json.load(f)
            return RuleParser.parse_json(data)
        except Exception as e:
            print(f"Error reading rule file {file_path}: {e}")
            return []
