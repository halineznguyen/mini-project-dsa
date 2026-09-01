import csv
from code.haversine import haversine

def parse_airports():
    # Airport information is stored in hash tables
    airport_code = set()
    airport_coor = {}
    airports_file = 'data/airports.dat'

    with open(airports_file, newline='') as file:
        reader = csv.reader(file, delimiter=',', quotechar='"')
        for airport in reader:
            airport_code.add(airport[4])
            airport_coor[airport[4]] = (airport[6], airport[7])

        return airport_code, airport_coor


def add_routes(airport_graph, airport_code, airport_coor):
    routes_file = 'data/routes.dat'

    with open(routes_file, newline='') as file:
        reader = csv.reader(file, delimiter=',')
        for route in reader:
            if route[2] in airport_code and route[4] in airport_code:
                source = route[2]
                destination = route[4]
                distance = haversine(source, destination, airport_coor)
                airport_graph.add_edge(source_airport=source, destination_airport=destination, distance=distance)
