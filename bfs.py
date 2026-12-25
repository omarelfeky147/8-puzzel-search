from collections import deque

from puzzle import GOAL_STATE, get_neighbors, reconstruct_path


def breadth_first_search(start_state):
    if start_state == GOAL_STATE:
        return [], [start_state], 0

    frontier = deque([start_state])
    came_from = {}
    visited = {start_state}
    explored_nodes = 0

    while frontier:
        current_state = frontier.popleft()
        explored_nodes += 1

        if current_state == GOAL_STATE:
            actions, states = reconstruct_path(came_from, current_state)
            return actions, states, explored_nodes

        for action, neighbor in get_neighbors(current_state):
            if neighbor in visited:
                continue

            visited.add(neighbor)
            came_from[neighbor] = (current_state, action)
            frontier.append(neighbor)

    return None, None, explored_nodes


if __name__ == "__main__":
    start_state = (
        (1, 2, 3),
        (4, 5, 6),
        (0, 7, 8),
    )

    actions, states, explored = breadth_first_search(start_state)
    print("Actions:", actions)
    print("States:", states)
    print("Explored Nodes:", explored)
