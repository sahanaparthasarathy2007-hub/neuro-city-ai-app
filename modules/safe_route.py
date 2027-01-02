
import heapq
import math


# Simulated Chennai road network
LOCATIONS = {
    "Central": (13.0827, 80.2707),
    "North": (13.1000, 80.2700),
    "East": (13.0900, 80.3000),
    "South": (13.0500, 80.2700),
    "West": (13.0800, 80.2400),
    "Safe Zone": (13.0350, 80.2500)
}

ROADS = {
    "Central": ["North", "East", "West", "South"],
    "North": ["Central", "East"],
    "East": ["Central", "North", "South"],
    "West": ["Central", "South"],
    "South": ["Central", "East", "West", "Safe Zone"],
    "Safe Zone": ["South"]
}

# Simulated flood risk for each location
FLOOD_RISK = {
    "Central": "Medium",
    "North": "High",
    "East": "Low",
    "South": "Medium",
    "West": "Low",
    "Safe Zone": "Low"
}


def distance(a, b):
    lat1, lon1 = LOCATIONS[a]
    lat2, lon2 = LOCATIONS[b]

    return math.sqrt(
        (lat1 - lat2) ** 2 +
        (lon1 - lon2) ** 2
    )


def heuristic(current, goal):
    return distance(current, goal)


def find_safe_route(start, goal):

    if start not in LOCATIONS or goal not in LOCATIONS:
        return None

    priority_queue = [(0, start)]
    came_from = {}
    cost_so_far = {start: 0}

    while priority_queue:

        _, current = heapq.heappop(priority_queue)

        if current == goal:
            path = [goal]

            while current in came_from:
                current = came_from[current]
                path.append(current)

            path.reverse()
            return path

        for neighbor in ROADS[current]:

            road_cost = distance(current, neighbor)

            risk = FLOOD_RISK[neighbor]

            if risk == "High":
                road_cost += 10
            elif risk == "Medium":
                road_cost += 3

            new_cost = cost_so_far[current] + road_cost

            if (
                neighbor not in cost_so_far
                or new_cost < cost_so_far[neighbor]
            ):
                cost_so_far[neighbor] = new_cost
                came_from[neighbor] = current

                priority = (
                    new_cost + heuristic(neighbor, goal)
                )

                heapq.heappush(
                    priority_queue,
                    (priority, neighbor)
                )

    return None
