import os
from typing import List, Optional, Dict, Any
from src.knowledge.models.rule_model import RuleModel
from src.knowledge.parser.rule_parser import RuleParser

class KnowledgeRepository:
    """
    Centralized architectural knowledge repository.
    Handles loading, storing, and searching rules.
    """
    def __init__(self, data_dir: str = None):
        if data_dir is None:
            # Default to the data directory in the same module
            data_dir = os.path.join(os.path.dirname(os.path.dirname(__file__)), "data")
        
        self.data_dir = data_dir
        self.rules: List[RuleModel] = []
        self.load_rules()

    def load_rules(self):
        """Loads all JSON rules from the data directory."""
        self.rules = []
        if not os.path.exists(self.data_dir):
            return

        for filename in os.listdir(self.data_dir):
            if filename.endswith(".json"):
                file_path = os.path.join(self.data_dir, filename)
                loaded_rules = RuleParser.parse_file(file_path)
                self.rules.extend(loaded_rules)
        
        print(f"KnowledgeRepository: Loaded {len(self.rules)} rules.")

    def get_all_rules(self) -> List[RuleModel]:
        return self.rules

    def get_rule_by_id(self, rule_id: str) -> Optional[RuleModel]:
        for rule in self.rules:
            if rule.rule_id == rule_id:
                return rule
        return None

    def search_by_jurisdiction(self, jurisdiction: str) -> List[RuleModel]:
        return [r for r in self.rules if r.jurisdiction.upper() == jurisdiction.upper()]

    def search_by_category(self, category: str) -> List[RuleModel]:
        return [r for r in self.rules if r.category.lower() == category.lower()]

    def search_by_keyword(self, query: str) -> List[RuleModel]:
        query = query.lower()
        results = []
        for rule in self.rules:
            if (query in rule.title.lower() or 
                query in rule.description.lower() or 
                any(query in tag.lower() for tag in rule.tags)):
                results.append(rule)
        return results

# Global singleton instance
knowledge_repo = KnowledgeRepository()
