def calculate_risk_index(integrity_score, viral_potential):
    risk = (0.6 * integrity_score) + (0.4 * viral_potential)
    
    if integrity_score > 70 and viral_potential > 50:
        risk += 10
        
    return min(max(risk, 0), 100)
