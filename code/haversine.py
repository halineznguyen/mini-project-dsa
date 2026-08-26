import math

def haversine(source, destination, airport_coor):
    latSource = float(airport_coor[source][0])
    lonSource = float(airport_coor[source][1])
    latDes = float(airport_coor[destination][0])
    lonDes = float(airport_coor[destination][1])

    dLat = (latDes - latSource) * math.pi / 180.0
    dLon = (lonDes - lonSource) * math.pi / 180.0

    latSource = (latSource) * math.pi / 180.0
    latDes = (latDes) * math.pi / 180.0

    # apply formulae
    a = (pow(math.sin(dLat / 2), 2) + pow(math.sin(dLon / 2), 2) * math.cos(latSource) * math.cos(latDes));
    rad = 6371
    c = 2 * math.asin(math.sqrt(a))
    return rad * c