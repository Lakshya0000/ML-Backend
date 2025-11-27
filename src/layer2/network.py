import networkx as nx
import random

class NetworkAnalyzer:
    def __init__(self):
        self.graph = nx.Graph()

    def build_graph(self, num_nodes=50):
        """
        Builds a random graph to simulate a social network.
        """
        # Create a scale-free graph (common for social networks)
        self.graph = nx.barabasi_albert_graph(num_nodes, 2)
        return self.graph

    def simulate_propagation(self, start_node=0, steps=5, infection_prob=0.3):
        """
        Simulates the spread of content from a start node.
        Returns the set of infected nodes and the graph.
        """
        if len(self.graph) == 0:
            self.build_graph()

        infected = {start_node}
        newly_infected = {start_node}

        for _ in range(steps):
            current_new_infected = set()
            for node in newly_infected:
                neighbors = list(self.graph.neighbors(node))
                for neighbor in neighbors:
                    if neighbor not in infected:
                        if random.random() < infection_prob:
                            infected.add(neighbor)
                            current_new_infected.add(neighbor)
            newly_infected = current_new_infected
            if not newly_infected:
                break
        
        return infected

    def calculate_viral_potential(self, infected_nodes):
        """
        Calculates viral potential based on the reach.
        Returns a score 0-100.
        """
        total_nodes = len(self.graph)
        if total_nodes == 0:
            return 0
        
        reach_ratio = len(infected_nodes) / total_nodes
        # Normalize: if > 50% reach, it's very high viral potential
        score = min(reach_ratio * 200, 100) 
        return score
