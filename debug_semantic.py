from src.client_ai.services.client_semantic_service import client_semantic_service

answers = {
    "BASIC_1": 5,
    "BASIC_2": True,
    "BASIC_3": True
}

result = client_semantic_service.analyze_client(answers)
profile = result["profile"]
family = profile["family"]

print(f"Profile Category: {profile['category']}")
print(f"Total Count: {family['total_count']}")
print(f"Has Elderly: {family['has_elderly']}")
print(f"Has Kids: {family['has_kids']}")
print(f"Members: {len(family['members'])}")
