from code.graph import Airport_Graph
from code.data import parse_airports, add_routes


def evaluation_test(airport_graph):
    evaluation_tests = [("SGN", "PQC"), ("SIN", "JFK"), ("LHR", "HND"), ("IPC", "CDG"), ("SYD", "EZE"), ("LAX", "NRT"), ("AGF", "MJK")]

    for source, destination in evaluation_tests:
        airport_graph.output(source, destination)


def main():
    airport_code, airport_coor = parse_airports()
    print("Number of parsed airports: ", len(airport_code))
    airport_graph = Airport_Graph(len(airport_code))

    for v in airport_code:
        airport_graph.init_node(v)

    add_routes(airport_graph, airport_code, airport_coor)

    print("Number of airports with routes: ", len([airport for airport, neighbors in airport_graph.adjacency_list.items() if len(neighbors) > 0]))
    print("Number of routes: ", sum([len(neighbors) for neighbors in airport_graph.adjacency_list.values() if len(neighbors) > 0]))

    # Take user input
    while True:
        mode_input = input("Enter i to input values, t to test, or press q to exit: ")

        match mode_input.lower():
            case "q":
                print("Stopping program")
                break
            case "t":
                evaluation_test(airport_graph)
            case "i":
                source_airport = input("Enter source airport: ")
                destination_airport = input("Enter destination airport: ")

                if source_airport not in airport_code:
                    print("Source airport invalid. Please enter another source.")
                    continue

                if destination_airport not in airport_code:
                    print("Destination airport invalid. Please enter another source.")
                    continue

                airport_graph.output(source_airport, destination_airport)


if __name__ == "__main__":
    main()
