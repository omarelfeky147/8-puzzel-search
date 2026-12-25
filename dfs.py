GOAL = (1, 2, 3, 4, 5, 6, 7, 8, 0)
MOVES = [("Up", -1, 0), ("Down", 1, 0), ("Left", 0, -1), ("Right", 0, 1)]


def print_board(state):
    for i in range(0, 9, 3):
        print(" ".join("." if x == 0 else str(x) for x in state[i:i + 3]))
    print("-" * 9)


def neighbors(state):
    z = state.index(0)
    r, c = divmod(z, 3)
    for name, dr, dc in MOVES:
        nr, nc = r + dr, c + dc
        if 0 <= nr < 3 and 0 <= nc < 3:
            nz = nr * 3 + nc
            lst = list(state)
            lst[z], lst[nz] = lst[nz], lst[z]
            yield name, tuple(lst)


def solve_dfs(start, max_depth=30):
    stack = [(start, [], [start], 0)]
    visited = set()
    expanded = 0

    while stack:
        state, moves, path, depth = stack.pop()
        if state == GOAL:
            return moves, path, expanded
        if depth >= max_depth or state in visited:
            continue

        visited.add(state)
        expanded += 1

        for name, nxt in reversed(list(neighbors(state))):
            if nxt not in visited:
                stack.append((nxt, moves + [name], path + [nxt], depth + 1))

    return None, [], expanded


if __name__ == "__main__":
    start = (1, 2, 3, 4, 5, 6, 0, 7, 8)
    print("Initial State:")
    print_board(start)

    moves, states, expanded = solve_dfs(start, max_depth=25)
    if moves is not None:
        print(f"Solved in {len(moves)} moves (expanded {expanded} nodes).")
        print("Moves:", " -> ".join(moves))
        for i, st in enumerate(states):
            print(f"\nStep {i}:")
            print_board(st)
    else:
        print(f"No solution within max_depth (expanded {expanded} nodes).")
