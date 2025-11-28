import math
import torch
import nltk
from transformers import pipeline
import numpy as np
from collections import Counter

try:
    nltk.data.find('tokenizers/punkt')
    nltk.data.find('tokenizers/punkt_tab')
except LookupError:
    nltk.download('punkt', quiet=True)
    nltk.download('punkt_tab', quiet=True)

class ForensicAnalyzer:
    def __init__(self):
        try:
            self.classifier = pipeline("text-classification", model="roberta-base-openai-detector")
        except Exception:
            print("Warning: specific model not found, using default sentiment-analysis as placeholder structure")
            self.classifier = pipeline("text-classification") 

    def check_synthid(self, text):
        if "SynthID-Text" in text: 
            return True
        return False

    def analyze_entropy(self, text):
        if not text:
            return 0.0
        
        counts = Counter(text)
        total_len = len(text)
        probs = [count / total_len for count in counts.values()]
        entropy = -sum(p * math.log2(p) for p in probs)
        return entropy

    def analyze_stylometry(self, text):
        tokens = nltk.word_tokenize(text)
        if not tokens:
            return {"ttr": 0, "avg_word_len": 0}

        ttr = len(set(tokens)) / len(tokens)
        
        avg_word_len = sum(len(word) for word in tokens) / len(tokens)

        return {
            "ttr": ttr,
            "avg_word_len": avg_word_len
        }

    def detect_ai_generated(self, text):
        try:
            result = self.classifier(text[:512])[0] 
            if result['label'] == 'Fake':
                transformer_prob = result['score']
            elif result['label'] == 'Real':
                transformer_prob = 1 - result['score']
            else:
                transformer_prob = result['score'] if result['label'] in ['POSITIVE', 'LABEL_1'] else 1 - result['score']
        except Exception as e:
            print(f"Model error: {e}")
            transformer_prob = 0.5

        entropy = self.analyze_entropy(text)
        
        style = self.analyze_stylometry(text)

        if style['ttr'] < 0.4: 
            transformer_prob += 0.1
        
        return min(max(transformer_prob, 0.0), 1.0), entropy, style
