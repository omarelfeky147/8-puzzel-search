GOAL_STATE = (
    (1, 2, 3),
    (4, 5, 6),
    (7, 8, 0)
)


def find_blank(state):
    for r in range(3):
        for c in range(3):
            if state[r][c] == 0:
                return r, c
    return None


def get_neighbors(state):
    r, c = find_blank(state)
    moves = [
        ("Up", -1, 0),
        ("Down", 1, 0),
        ("Left", 0, -1),
        ("Right", 0, 1)
    ]
    neighbors = []

    for action, dr, dc in moves:
        nr, nc = r + dr, c + dc
        if 0 <= nr < 3 and 0 <= nc < 3:
            grid = [list(row) for row in state]
            grid[r][c], grid[nr][nc] = grid[nr][nc], grid[r][c]
            new_state = tuple(tuple(row) for row in grid)
            neighbors.append((action, new_state))

    return neighbors


def manhattan_distance(state):
    distance = 0
    for r in range(3):
        for c in range(3):
            val = state[r][c]
            if val != 0:
                goal_r, goal_c = divmod(val - 1, 3)
                distance += abs(r - goal_r) + abs(c - goal_c)
    return distance


def reconstruct_path(came_from, current):
    actions = []
    states = [current]
    while current in came_from:
        current, action = came_from[current]
        actions.append(action)
        states.append(current)
    actions.reverse()
    states.reverse()
    return actions, states


def is_solvable(state):
    flat = [num for row in state for num in row if num != 0]
    inversions = 0
    for i in range(len(flat)):
        for j in range(i + 1, len(flat)):
            if flat[i] > flat[j]:
                inversions += 1
    return inversions % 2 == 0