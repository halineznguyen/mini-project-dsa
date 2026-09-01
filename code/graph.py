import time
from code.heapq import PriorityQueue

class Airport_Graph:
    def __init__(self, num_airports):
        self.num_airports = num_airports
        self.adjacency_list = {}
        self.reverse_adjacency_list = {}

    def init_node(self, airport_code):
        self.adjacency_list[airport_code] = []

    def add_edge(self, source_airport, destination_airport, distance):
        self.adjacency_list[source_airport] += [(destination_airport, distance)]
        self.reverse_adjacency_list[destination_airport] = [(source_airport, distance)]
    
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

    def unoptimized_bfs(self, source_airport, destination_airport):
        start_time = time.time()
        visited = {}
        queue = [source_airport]
        visited[source_airport] = None

        while queue:
            current_airport = queue.pop(0)

            # Once the current reach the destination airport, return results
            if current_airport == destination_airport:
                path = []
                distance = 0
                while current_airport:
                    path.append(current_airport)
                    current_airport = visited[current_airport]

                path.reverse()
                for i in range(len(path) - 1):
                    distance += self.get_distance(path[i],path[i + 1])

                end_time = time.time()
                return " -> ".join(path), len(path), round(distance), round(end_time - start_time, 4)

            for neighbor in self.adjacency_list[current_airport]:
                if neighbor[0] not in visited:
                    visited[neighbor[0]] = current_airport
                    queue.append(neighbor[0])

        end_time = time.time()
        return None, round(end_time - start_time, 4)

    def dijkstra(self, source_airport, destination_airport):
        start_time = time.time()
        dist = {airport: float('inf') for airport in self.adjacency_list}
        pq = PriorityQueue()
        pq.insert(source_airport, 0)
        dist[source_airport] = 0
        predecessor = {}
        predecessor[source_airport] = None

        while pq:
            current_pair = pq.extract_min()
            if current_pair is None:
                break
            current, current_distance = current_pair

            # Once the current reach the destination airport, return results
            if current == destination_airport:
                path = []
                while current:
                    path.append(current)
                    current = predecessor[current]

                path.reverse()
                end_time = time.time()
                return " -> ".join(path), len(path), round(dist[destination_airport]), round(end_time - start_time, 4)

            for neighbor, distance_to_current in self.adjacency_list[current]:
                if dist[neighbor] > current_distance + distance_to_current:
                    dist[neighbor] = current_distance + distance_to_current
                    pq.insert(neighbor, dist[neighbor])
                    predecessor[neighbor] = current
        end_time = time.time()
        return None, round(end_time - start_time, 4)

    def unoptimized_dijkstra(self, source_airport, destination_airport):
        start_time = time.time()
        dist = {airport: float('inf') for airport in self.adjacency_list}
        predecessors = {airport: None for airport in self.adjacency_list}
        
        dist[source_airport] = 0
        visited = {airport: False for airport in self.adjacency_list}

        for i in self.adjacency_list:
            min_distance = float('inf')
            u = None
            for i in self.adjacency_list:
                if not visited[i] and dist[i] < min_distance:
                    min_distance = dist[i]
                    u = i

            if u == destination_airport:
                path = []
                current = destination_airport
                while current is not None:
                    path.insert(0, current)
                    current = predecessors[current]
                    if current == source_airport:
                        path.insert(0, source_airport)
                        break
                end_time = time.time()
                return " -> ".join(path), len(path), round(dist[destination_airport]), round(end_time - start_time, 4)

            if u is None:
                break

            visited[u] = True

            for neighbor in self.adjacency_list[u]:
                neighbor_airport, distance = neighbor
                if distance != 0 and not visited[neighbor_airport]:
                    alt = dist[u] + distance
                    if alt < dist[neighbor_airport]:
                        dist[neighbor_airport] = alt
                        predecessors[neighbor_airport] = u
        end_time = time.time()
        return None, round(end_time - start_time, 4)

    def output(self, source_airport, destination_airport):
        bfs_output = self.unoptimized_bfs(source_airport, destination_airport)
        if bfs_output[0] is None:
            u_bfs_airports_path, u_bfs_airports_count, u_bfs_distance= [None] * 3
            u_bfs_time = bfs_output[1]
        else:
            u_bfs_airports_path, u_bfs_airports_count, u_bfs_distance, u_bfs_time = bfs_output

        dijkstra_output = self.dijkstra(source_airport, destination_airport)
        if dijkstra_output[0] is None:
            dijkstra_airports_path, dijkstra_airports_count, dijkstra_distance = [None] * 3
            dijkstra_time = dijkstra_output[1]
        else:
            dijkstra_airports_path, dijkstra_airports_count, dijkstra_distance, dijkstra_time = dijkstra_output

        u_dijkstra_output = self.unoptimized_dijkstra(source_airport, destination_airport)
        if u_dijkstra_output[0] is None:
            u_dijkstra_airports_path, u_dijkstra_airports_count, u_dijkstra_distance = [None] * 3
            u_dijkstra_time = u_dijkstra_output[1]
        else:
            u_dijkstra_airports_path, u_dijkstra_airports_count, u_dijkstra_distance, u_dijkstra_time = u_dijkstra_output

        headers = ["Metric", "UnOpt Minimum-Stop", "Shortest Distance", "UnOpt Shortest Distance"]
        rows = [
            [
                "Route",
                u_bfs_airports_path if u_bfs_airports_path is not None else "N\\A",
                dijkstra_airports_path if dijkstra_airports_path is not None else "N\\A",
                u_dijkstra_airports_path if u_dijkstra_airports_path is not None else "N\\A"
            ],
            [
                "Number of Flights",
                str(u_bfs_airports_count - 1) if u_bfs_airports_count is not None else "N\\A",
                str(dijkstra_airports_count -1) if dijkstra_airports_count is not None else "N\\A",
                str(u_dijkstra_airports_count -1) if u_dijkstra_airports_count is not None else "N\\A"
            ],
            [
                "Number of Intermedia Stops",
                str(u_bfs_airports_count - 2) if u_bfs_airports_count is not None else "N\\A",
                str(dijkstra_airports_count - 2) if dijkstra_airports_count is not None else "N\\A",
                str(u_dijkstra_airports_count - 2) if u_dijkstra_airports_count is not None else "N\\A"
            ],
            [
                "Total Estimated Distance",
                f"{u_bfs_distance} km" if u_bfs_distance is not None else "N\\A",
                f"{dijkstra_distance} km" if dijkstra_distance is not None else "N\\A",
                f"{u_dijkstra_distance} km" if u_dijkstra_distance is not None else "N\\A"
            ],
            [
                "Running Time",
                f"{u_bfs_time} seconds" if u_bfs_time is not None else "N\\A",
                f"{dijkstra_time} seconds" if dijkstra_time is not None else "N\\A",
                f"{u_dijkstra_time} seconds" if u_dijkstra_time is not None else "N\\A"
            ]
        ]
        all_data = [headers] + rows

        col_widths = [max(len(str(row[i])) for row in all_data) for i in range(len(headers))]
        format_template = " | ".join(f"{{:<{w}}}" for w in col_widths)
        seperator = "-+-".join("-" * w for w in col_widths)
        print(f"Routes from {source_airport} to {destination_airport}:")
        print(format_template.format(*headers))
        print(seperator)
        for row in rows:
            print(format_template.format(*row))


# def bidirectional_bfs(self, source_airport, destination_airport):
        # start_time = time.time()
        # visited_start = {}
        # visited_end = {}
        # visited_start[source_airport] = None
        # visited_end[destination_airport] = None
        # queue_start = [[source_airport]]
        # queue_end = [destination_airport]
        # intersect_node = None

        # while queue_start and queue_end:
        #     # Queue start
        #     level_start = queue_start.pop(0)
        #     level_queue_start = []
        #     for current in level_start:
        #         for airport in self.adjacency_list[current]:
        #             if airport[0] not in visited_start:
        #                 visited_start[airport[0]] = current
        #                 level_queue_start.append(airport[0])
    
        #                 if airport[0] in visited_end:
        #                     intersect_node = airport[0]
        #             if intersect_node:
        #                 break
        #         if intersect_node:
        #             break
        #     queue_start.append(level_queue_start)

        #     # Queue end
        #     level_end = queue_start.pop(0)
        #     level_queue_end = []
        #     for current in level_end:
        #         for airport in self.reverse_adjacency_list[current]:
        #             if airport[0] not in visited_end:
        #                 visited_end[airport[0]] = current
        #                 level_queue_end.append(airport[0])
    
        #                 if airport[0] in visited_start:
        #                     intersect_node = airport[0]
        #                     break
        #             if intersect_node:
        #                 break
        #         if intersect_node:
        #             break

        #     queue_end.append(level_queue_end)

        # if intersect_node is None:
        #     return None

        # path = []
        # current = intersect_node
        # while current is not None:
        #     path.append(current)
        #     current = visited_start[current]
        # path.reverse()
        # current = visited_end.get(intersect_node)
        # while current is not None:
        #     path.append(current)
        #     current = visited_end.get(current)

        # distance = 0
        # for i in range(len(path) - 1):
        #     distance += self.get_distance(path[i],path[i + 1])

        # end_time = time.time()
        # return " -> ".join(path), len(path), round(distance), round(end_time - start_time, 4)