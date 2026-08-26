from code.graph import Airport_Graph
from code.data import parse_airports, add_routes

airport_code, airport_coor = parse_airports()
airport_graph = Airport_Graph(len(airport_code))

for v in airport_code:
    airport_graph.init_node(v)

add_routes(airport_graph, airport_code, airport_coor)

source_airport = input("Enter source airport: ")
destination_airport = input("Enter destination airport: ")

print(airport_graph.output(source_airport, destination_airport))
