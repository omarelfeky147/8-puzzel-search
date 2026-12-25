GOAL_STATE = (1, 2, 3,
              4, 5, 6,
              7, 8, 0)


def print_board(state):
    for i in range(0, 9, 3):
        row = state[i:i + 3]
        print(" ".join("." if x == 0 else str(x) for x in row))
    print("-" * 9)


def get_neighbors(state):
    zero_idx = state.index(0)
    row, col = divmod(zero_idx, 3)

    moves = [
        ("Up", -1, 0),
        ("Down", 1, 0),
        ("Left", 0, -1),
        ("Right", 0, 1),
    ]

    neighbors = []
    for name, dr, dc in moves:
        nr, nc = row + dr, col + dc
        if 0 <= nr < 3 and 0 <= nc < 3:
            new_idx = nr * 3 + nc
            state_list = list(state)
            state_list[zero_idx], state_list[new_idx] = state_list[new_idx], state_list[zero_idx]
            neighbors.append((name, tuple(state_list)))
    return neighbors


def dfs_8_puzzle(start_state, max_depth=30):
    if start_state == GOAL_STATE:
        return [], [start_state], 1

    stack = [(start_state, [], [start_state], 0)]
    visited = set()
    nodes_expanded = 0

    while stack:
        state, moves, states, depth = stack.pop()

        if state == GOAL_STATE:
            return moves, states, nodes_expanded

        if depth >= max_depth:
            continue

        if state in visited:
            continue
        visited.add(state)

        nodes_expanded += 1

        for move_name, next_state in reversed(get_neighbors(state)):
            if next_state not in visited:
                stack.append((
                    next_state,
                    moves + [move_name],
                    states + [next_state],
                    depth + 1
                ))

    return None, [], nodes_expanded


if __name__ == "__main__":
    start = (1, 2, 3,
             4, 5, 6,
             0, 7, 8)

    print("Initial State:")
    print_board(start)

    moves, states, expanded = dfs_8_puzzle(start, max_depth=25)

    if moves is not None:
        print(f"Solved in {len(moves)} moves (expanded {expanded} nodes).")
        print("Moves:", " -> ".join(moves))
        print("\nSteps:")
        for i, st in enumerate(states):
            print(f"Step {i}:")
            print_board(st)
    else:
        print(f"No solution found within max_depth (expanded {expanded} nodes).")
