import random

def calculate_win_probability(requirements: dict) -> dict:
    """
    Heuristic-based win probability calculator.
    """
    base_score = 50
    reasons = []

    # Logic: If we mention Python/AI, we are good at it (mock logic)
    reqs_text = " ".join(requirements.get("key_requirements", [])).lower()
    
    if "ai" in reqs_text or "intelligence" in reqs_text:
        base_score += 20
        reasons.append("Strong capability in AI match")
    
    if "cloud" in reqs_text:
        base_score += 10
        reasons.append("Cloud aligned")

    # Random noise for demo variance
    base_score += random.randint(-5, 5)
    
    final_score = min(max(base_score, 0), 99)
    
    return {
        "score": final_score,
        "rating": "High" if final_score > 70 else "Medium",
        "reasons": reasons
    }

def estimate_pricing(requirements: dict) -> dict:
    """
    Rule-based pricing estimator.
    """
    # Mock logic based on complexity keyword counting
    req_count = len(requirements.get("key_requirements", []))
    min_price = 10000 + (req_count * 5000)
    max_price = min_price * 1.5
    
    return {
        "min": min_price,
        "max": max_price,
        "currency": "USD"
    }
