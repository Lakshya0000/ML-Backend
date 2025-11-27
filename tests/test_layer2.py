import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from src.layer2.network import NetworkAnalyzer
from src.layer2.fusion import calculate_risk_index

def test_layer2():
    print("Testing Layer 2...")
    
    # 1. Network Analysis
    analyzer = NetworkAnalyzer()
    graph = analyzer.build_graph(num_nodes=20)
    assert len(graph) == 20, "Graph should have 20 nodes"
    
    infected = analyzer.simulate_propagation(start_node=0, steps=3)
    print(f"Infected nodes: {len(infected)}")
    
    viral_score = analyzer.calculate_viral_potential(infected)
    print(f"Viral Potential: {viral_score}")

    # 2. Fusion
    integrity_score = 80 # High likelihood of fake
    risk = calculate_risk_index(integrity_score, viral_score)
    print(f"Risk Index (Integrity=80, Viral={viral_score}): {risk}")
    
    print("Layer 2 Tests Completed Successfully")

if __name__ == "__main__":
    test_layer2()
