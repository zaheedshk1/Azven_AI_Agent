from typing import List, Dict, Any
from src.client_ai.models.client_models import ClientProfile, ClientCategory, LifestyleType, PrivacyLevel, FamilyStructure, FamilyMember, AgeGroup, RelationshipType
from src.client_ai.ontology.client_profile_ontology import ClientOntology

class ClientClassifier:
    """Classifies client data into symbolic profiles and lifestyle categories."""

    def classify(self, data: Dict[str, Any]) -> ClientProfile:
        """
        Main entry point for client classification.
        """
        client_id = data.get("client_id", "unknown")
        
        # 1. Parse Family
        family_data = data.get("family", {})
        family_structure = self._parse_family_structure(family_data)
        
        # 2. Determine Category
        category = self._determine_category(data, family_structure)
        
        # 3. Infer Lifestyle
        lifestyle = self._infer_lifestyle(data, category)
        
        # 4. Infer Privacy
        privacy = self._infer_privacy(data, category, lifestyle)
        
        # 5. Extract Occupation
        occupations = data.get("occupations", [])
        
        return ClientProfile(
            client_id=client_id,
            category=category,
            family=family_structure,
            lifestyle=lifestyle,
            privacy_preference=privacy,
            occupation=occupations,
            metadata=data.get("metadata", {})
        )

    def _parse_family_structure(self, family_data: Dict[str, Any]) -> FamilyStructure:
        members_data = family_data.get("members", [])
        members = []
        for m in members_data:
            members.append(FamilyMember(
                id=m.get("id", "m"),
                age_group=AgeGroup(m.get("age_group", "ADULT")),
                relationship=RelationshipType(m.get("relationship", "OTHER")),
                occupation=m.get("occupation"),
                mobility_constraints=m.get("mobility_constraints", False),
                privacy_priority=m.get("privacy_priority", 0.5)
            ))
        
        has_elderly = any(m.age_group == AgeGroup.ELDERLY for m in members)
        has_kids = any(m.age_group in [AgeGroup.TODDLER, AgeGroup.KID] for m in members)
        is_multi_generational = (has_elderly and has_kids) or (has_elderly and any(m.age_group == AgeGroup.ADULT for m in members))
        
        return FamilyStructure(
            members=members,
            total_count=len(members),
            has_elderly=has_elderly,
            has_kids=has_kids,
            is_multi_generational=is_multi_generational
        )

    def _determine_category(self, data: Dict[str, Any], family: FamilyStructure) -> ClientCategory:
        # Check explicit category if provided
        explicit = data.get("category")
        if explicit and explicit in ClientCategory.__members__:
            return ClientCategory(explicit)
        
        # Implicit reasoning
        if family.total_count == 1:
            return ClientCategory.SINGLE
        if family.total_count == 2 and any(m.relationship == RelationshipType.SPOUSE for m in family.members):
            return ClientCategory.COUPLE
        if family.is_multi_generational or family.total_count > 4:
            return ClientCategory.JOINT_FAMILY
        if family.has_kids:
            return ClientCategory.NUCLEAR_FAMILY
            
        return ClientCategory.NUCLEAR_FAMILY # Default fallback

    def _infer_lifestyle(self, data: Dict[str, Any], category: ClientCategory) -> List[LifestyleType]:
        inferred = []
        
        # Use ontology defaults
        if category in ClientOntology.PROFILES:
            inferred.extend(ClientOntology.PROFILES[category]["lifestyle"])
            
        # Check input signals
        if data.get("is_luxury") or data.get("budget_category") == "HIGH":
            if LifestyleType.LUXURY not in inferred:
                inferred.append(LifestyleType.LUXURY)
        
        if data.get("wfh") or data.get("remote_work"):
            if LifestyleType.PRODUCTIVITY not in inferred:
                inferred.append(LifestyleType.PRODUCTIVITY)
                
        if data.get("social_frequency") == "HIGH":
            if LifestyleType.SOCIAL not in inferred:
                inferred.append(LifestyleType.SOCIAL)
        
        return list(set(inferred))

    def _infer_privacy(self, data: Dict[str, Any], category: ClientCategory, lifestyle: List[LifestyleType]) -> PrivacyLevel:
        # Default from ontology
        privacy = PrivacyLevel.MODERATE
        if category in ClientOntology.PROFILES:
            privacy = ClientOntology.PROFILES[category]["privacy"]
            
        # Refine by signals
        if LifestyleType.PRIVATE in lifestyle:
            return PrivacyLevel.HIGH
        if LifestyleType.SOCIAL in lifestyle and category != ClientCategory.JOINT_FAMILY:
            return PrivacyLevel.SOCIAL
            
        return privacy
