import heapq

def greedy_search(start_state, goal_state, get_children, heuristic):

    priority_queue = []
    heapq.heappush(priority_queue, (heuristic(start_state), start_state))

    visited = set()
    parent = {}

    explored_nodes = []

    while priority_queue:

        h, current = heapq.heappop(priority_queue)

        if current in visited:
            continue

        visited.add(current)
        explored_nodes.append(current)

        if current == goal_state:

            path = []
            node = goal_state

            while node in parent:
                path.append(node)
                node = parent[node]

            path.append(start_state)
            path.reverse()

            return path, explored_nodes

        for child in get_children(current):

            if child not in visited:
                parent[child] = current

                heapq.heappush(
                    priority_queue,
                    (heuristic(child), child)
                )

    return None, explored_nodes
