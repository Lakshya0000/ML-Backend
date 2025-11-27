def calculate_integrity_score(ai_prob, entropy_score, stylometry_score, synthid_detected):
    """
    Calculates the final Integrity Score (0-100).
    0 = Real (High Integrity)
    100 = Fake (Low Integrity / AI Generated)
    """
    
    # Base score from Transformer Probability (0.0 to 1.0)
    score = ai_prob * 100
    
    # Adjust based on SynthID (Strong indicator)
    if synthid_detected:
        score = 100 # Certainty
        return score

    # Adjust based on Entropy
    # Low entropy might indicate machine generation (repetitive)
    # This is heuristic and depends on the text type.
    # For this simple logic, we'll just use it as a small modifier.
    # Assuming entropy_score is typically 3.0-5.0 for English text.
    if entropy_score < 3.5:
        score += 10
    
    # Adjust based on Stylometry
    # If TTR is low (repetitive), increase score
    if stylometry_score.get('ttr', 1.0) < 0.4:
        score += 10

    return min(max(score, 0), 100)
