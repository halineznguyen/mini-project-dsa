import time

class Airport_Graph:
    def __init__(self, num_airports):
        self.num_airports = num_airports
        self.adjacency_list = {}

    def init_node(self, airport_code):
        self.adjacency_list[airport_code] = []

    def add_edge(self, source_airport, destination_airport, distance):
        self.adjacency_list[source_airport] += [(destination_airport, distance)]
    
    def has_route(self, source_airport, destination_airport):
        if self.adjacency_list.get(source_airport) is None:
            return False
        
        for neighbors in self.adjacency_list.get(source_airport):
            if neighbors[0] == destination_airport:
                return True

        return False
        
    def get_distance(self, source_airport, destination_airport):
        if self.adjacency_list.get(source_airport) is None:
            return 0
        
        for airport, distance in self.adjacency_list.get(source_airport):
            if airport == destination_airport:
                return distance

        return 0

    def bfs(self, source_airport, destination_airport):
        start_time = time.time()
        visited = {}
        queue = [source_airport]
        visited[source_airport] = None
        while queue:
            current_airport = queue.pop(0)

            if current_airport == destination_airport:
                path = []
                distance = 0
                while current_airport:
                    path.append(current_airport)
                    current_airport = visited[current_airport]
                for i in range(len(path[::-1]) - 1):
                    distance += self.get_distance(path[i],path[i + 1])

                end_time = time.time()
                return path[::-1], distance, end_time - start_time

            for neighbor in self.adjacency_list[current_airport]:
                if neighbor[0] not in visited:
                    visited[neighbor[0]] = current_airport
                    queue.append(neighbor[0])

    def dijkstra(self, source_airport, destination_airport):
        start_time = time.time()
        dist = {airport: float('inf') for airport in self.adjacency_list}
        predecessors = {airport: None for airport in self.adjacency_list}
        
        dist[source_airport] = 0
        visited = {airport: False for airport in self.adjacency_list}

        for _ in self.adjacency_list:
            min_distance = float('inf')
            u = None
            for i in self.adjacency_list:
                if not visited[i] and dist[i] < min_distance:
                    min_distance = dist[i]
                    u = i

            if u is None or u == destination_airport:
                break

            visited[u] = True

            for neighbor in self.adjacency_list[u]:
                neighbor_airport, distance = neighbor
                if distance != 0 and not visited[neighbor_airport]:
                    alt = dist[u] + distance
                    if alt < dist[neighbor_airport]:
                        dist[neighbor_airport] = alt
                        predecessors[neighbor_airport] = u


        path = []
        current = destination_airport
        while current is not None:
            path.insert(0, current)
            current = predecessors[current]
            if current == source_airport:
                path.insert(0, source_airport)
                break

        end_time = time.time()
        return path, dist[destination_airport], end_time - start_time

    def output(self, source_airport, destination_airport):
        bfs_airports, bfs_distance, bfs_time = self.bfs(source_airport, destination_airport)
        dijkstra_airports, dijkstra_distance, dijkstra_time = self.dijkstra(source_airport, destination_airport)

        smallest_route = " -> ".join(bfs_airports)
        smallest_airports_count = len(bfs_airports)

        shortest_route = " -> ".join(dijkstra_airports)
        shortest_airports_count = len(dijkstra_airports)

        smallest_distance = round(bfs_distance)
        shortest_distance = round(dijkstra_distance)

        result = f"""
        • Minimum-stop route:
            o Route: {smallest_route}
            o Number of flights: {smallest_airports_count - 1}
            o Number of intermediate stops: {smallest_airports_count - 2}
            o Total estimated distance: {smallest_distance} km
            o Running time: {round(bfs_time, 4)} seconds
        • Shortest-distance route:
            o Route: {shortest_route}
            o Number of flights: {shortest_airports_count - 1}
            o Number of intermediate stops: {shortest_airports_count - 2}
            o Total estimated distance: {shortest_distance} km
            o Running time: {round(dijkstra_time, 4)} seconds
        """

        return result
