import heapq
from collections import defaultdict
from .models import Edge

def find_shortest_path(source_id, destination_id):
    print("Source ID:", source_id)
    print("Destination ID:", destination_id)

    edges = Edge.objects.all()

    graph = defaultdict(list)
    edges = Edge.objects.all()
    for edge in edges:
        graph[edge.source_id].append((edge.destination_id, edge.latency))
        print(edge.source_id, "->", edge.destination_id, ":", edge.latency)


    distances = {source_id: 0}
    previous = {}
    priority_queue = [(0, source_id)]

    while priority_queue:
        current_latency, current_node = heapq.heappop(priority_queue)
        if current_latency > distances.get(current_node, float('inf')):
            continue

        if current_node == destination_id:
            break
        for neighbor, latency in graph[current_node]:
            new_latency = current_latency + latency
            if new_latency < distances.get(neighbor, float('inf')):
                distances[neighbor] = new_latency
                previous[neighbor] = current_node
                heapq.heappush(priority_queue, (new_latency, neighbor))

    if destination_id not in distances:
        return None, []
    
    path = []
    current_node = destination_id
    while current_node!= source_id:
        path.append(current_node)
        current_node = previous[current_node]
    path.append(source_id)
    path.reverse()
    return distances[destination_id], path