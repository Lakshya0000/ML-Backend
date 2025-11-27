import math
import torch
import nltk
from transformers import pipeline
import numpy as np
from collections import Counter

# Ensure NLTK data is available
try:
    nltk.data.find('tokenizers/punkt')
    nltk.data.find('tokenizers/punkt_tab')
except LookupError:
    nltk.download('punkt', quiet=True)
    nltk.download('punkt_tab', quiet=True)

class ForensicAnalyzer:
    def __init__(self):
        # Initialize Transformer Pipeline (using a lightweight model for demo if needed, 
        # but 'roberta-base-openai-detector' is standard for this. 
        # Using a generic text-classification for now to avoid huge downloads if not cached,
        # but in production use a specific model)
        try:
            self.classifier = pipeline("text-classification", model="roberta-base-openai-detector")
        except Exception:
            # Fallback if model not found or network issue
            print("Warning: specific model not found, using default sentiment-analysis as placeholder structure")
            self.classifier = pipeline("text-classification") 

    def check_synthid(self, text):
        """
        Mock implementation of SynthID.
        Real implementation would import synthid and use credentials.
        """
        # Mock logic: if text contains "SynthID" or specific hidden pattern (simulated)
        if "SynthID-Text" in text: # Very basic mock trigger
            return True
        return False

    def analyze_entropy(self, text):
        """
        Calculates Shannon entropy of the text.
        Higher entropy -> more random/human-like (usually).
        Lower entropy -> more repetitive/machine-like.
        """
        if not text:
            return 0.0
        
        # Character-level entropy
        counts = Counter(text)
        total_len = len(text)
        probs = [count / total_len for count in counts.values()]
        entropy = -sum(p * math.log2(p) for p in probs)
        return entropy

    def analyze_stylometry(self, text):
        """
        Analyzes stylistic features.
        Returns a dictionary of metrics.
        """
        tokens = nltk.word_tokenize(text)
        if not tokens:
            return {"ttr": 0, "avg_word_len": 0}

        # Type-Token Ratio (TTR) - measure of vocabulary richness
        ttr = len(set(tokens)) / len(tokens)
        
        # Average Word Length
        avg_word_len = sum(len(word) for word in tokens) / len(tokens)

        return {
            "ttr": ttr,
            "avg_word_len": avg_word_len
        }

    def detect_ai_generated(self, text):
        """
        Ensemble approach.
        Returns a probability (0.0 to 1.0) of being AI-generated.
        """
        # 1. Transformer Score
        try:
            result = self.classifier(text[:512])[0] # Truncate for model
            # Assuming label 'Fake' or 'Real' - adjust based on model
            # roberta-base-openai-detector: Label 'Fake' = AI, 'Real' = Human
            if result['label'] == 'Fake':
                transformer_prob = result['score']
            elif result['label'] == 'Real':
                transformer_prob = 1 - result['score']
            else:
                # Fallback for other models
                transformer_prob = result['score'] if result['label'] in ['POSITIVE', 'LABEL_1'] else 1 - result['score']
        except Exception as e:
            print(f"Model error: {e}")
            transformer_prob = 0.5

        # 2. Entropy Check (Heuristic: AI tends to have slightly lower entropy in some contexts, 
        # but this is complex. We'll use it as a feature, but for this simple scoring 
        # we might just return it for the fusion layer or adjust prob slightly)
        entropy = self.analyze_entropy(text)
        
        # 3. Stylometry
        style = self.analyze_stylometry(text)

        # Fusion Logic (Simplified for Demo)
        # If TTR is very low, increase AI probability
        if style['ttr'] < 0.4: 
            transformer_prob += 0.1
        
        return min(max(transformer_prob, 0.0), 1.0), entropy, style

