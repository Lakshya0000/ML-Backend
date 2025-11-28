def calculate_integrity_score(ai_prob, entropy_score, stylometry_score, synthid_detected):
    score = ai_prob * 100
    
    if synthid_detected:
        score = 100 
        return score

    if entropy_score < 3.5:
        score += 10
    
    if stylometry_score.get('ttr', 1.0) < 0.4:
        score += 10

    return min(max(score, 0), 100)
