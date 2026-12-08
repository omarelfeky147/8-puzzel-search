import heapq
from itertools import count

from puzzle import (
    GOAL_STATE,
    get_neighbors,
    reconstruct_path
)


def uniform_cost_search(start_state):

    if start_state == GOAL_STATE:
        return [], [start_state], 0

    priority_queue = []
    counter = count()

    heapq.heappush(
        priority_queue,
        (0, next(counter), start_state)
    )

    came_from = {}
    cost_so_far = {start_state: 0}

    explored = set()
    explored_nodes = 0

    while priority_queue:

        current_cost, _, current_state = heapq.heappop(
            priority_queue
        )

        if current_cost != cost_so_far[current_state]:
            continue

        if current_state in explored:
            continue

        explored.add(current_state)
        explored_nodes += 1

        if current_state == GOAL_STATE:

            actions, states = reconstruct_path(
                came_from,
                current_state
            )

            return actions, states, explored_nodes

        for action, neighbor in get_neighbors(current_state):

            new_cost = current_cost + 1

            if new_cost < cost_so_far.get(
                neighbor, float("inf")
            ):

                cost_so_far[neighbor] = new_cost

                came_from[neighbor] = (
                    current_state,
                    action
                )

                heapq.heappush(
                    priority_queue,
                    (
                        new_cost,
                        next(counter),
                        neighbor
                    )
                )

    return None, None, explored_nodes


# Example
if __name__ == "__main__":

    start_state = (
        (1, 2, 3),
        (4, 5, 6),
        (0, 7, 8)
    )

    actions, states, explored = uniform_cost_search(
        start_state
    )

    print("Actions:", actions)
    print("States:", states)
    print("Explored Nodes:", explored)
