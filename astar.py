import heapq
from puzzle import GOAL_STATE, get_neighbors, manhattan_distance, reconstruct_path


def solve(start_state):
    explored_nodes = 0

    if start_state == GOAL_STATE:
        return [], [start_state], explored_nodes

    counter = 0
    open_heap = [(manhattan_distance(start_state), counter, 0, start_state)]
    best_g = {start_state: 0}
    came_from = {}
    closed_set = set()

    while open_heap:
        _, _, current_g, current_state = heapq.heappop(open_heap)

        if current_state in closed_set:
            continue

        closed_set.add(current_state)
        explored_nodes += 1

        if current_state == GOAL_STATE:
            actions, states = reconstruct_path(came_from, current_state)
            return actions, states, explored_nodes

        for action, next_state in get_neighbors(current_state):
            if next_state in closed_set:
                continue

            tentative_g = current_g + 1

            if tentative_g < best_g.get(next_state, float("inf")):
                best_g[next_state] = tentative_g
                came_from[next_state] = (current_state, action)
                f_score = tentative_g + manhattan_distance(next_state)
                counter += 1
                heapq.heappush(open_heap, (f_score, counter, tentative_g, next_state))

    return None, None, explored_nodes
