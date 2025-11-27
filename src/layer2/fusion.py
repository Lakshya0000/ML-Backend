def calculate_risk_index(integrity_score, viral_potential):
    """
    Combines Integrity Score (Layer 1) and Viral Potential (Layer 2)
    to create a final Incident Risk Index (1-100).
    
    Integrity Score: 0 (Real) -> 100 (Fake)
    Viral Potential: 0 (No spread) -> 100 (Viral)
    """
    
    # Weighted Average
    # We prioritize Integrity Score slightly more (e.g., 60%)
    # Risk = 0.6 * Integrity + 0.4 * Viral
    
    risk = (0.6 * integrity_score) + (0.4 * viral_potential)
    
    # Boost risk if both are high
    if integrity_score > 70 and viral_potential > 50:
        risk += 10
        
    return min(max(risk, 0), 100)
