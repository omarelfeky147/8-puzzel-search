from typing import Dict, List, Optional, Set, Tuple

State = Tuple[int, ...]
GOAL_STATE: State = (1, 2, 3, 4, 5, 6, 7, 8, 0)  # 0 يمثل الخانة الفارغة


def print_board(state: State) -> None:
    for i in range(0, 9, 3):
        row = state[i : i + 3]
        print(" ".join("." if x == 0 else str(x) for x in row))
    print("-" * 10)


def get_neighbors(state: State) -> List[Tuple[State, str]]:
    neighbors: List[Tuple[State, str]] = []
    zero_idx = state.index(0)
    row, col = divmod(zero_idx, 3)

    moves = [
        (-1, 0, "UP"),
        (1, 0, "DOWN"),
        (0, -1, "LEFT"),
        (0, 1, "RIGHT"),
    ]

    for dr, dc, action in moves:
        nr, nc = row + dr, col + dc
        if 0 <= nr < 3 and 0 <= nc < 3:
            new_idx = nr * 3 + nc
            board_list = list(state)
            board_list[zero_idx], board_list[new_idx] = board_list[new_idx], board_list[zero_idx]
            neighbors.append((tuple(board_list), action))

    return neighbors


def dfs_8_puzzle(
    start_state: State,
    max_depth: int = 30,
) -> Optional[Tuple[List[Tuple[str, State]], int]]:
    if start_state == GOAL_STATE:
        return ([], 0)

    # Stack عناصره: (state, path_of_actions_and_states, depth)
    stack: List[Tuple[State, List[Tuple[str, State]], int]] = [
        (start_state, [], 0)
    ]
    visited: Set[State] = set()
    nodes_expanded = 0

    while stack:
        current, path, depth = stack.pop()

        if current == GOAL_STATE:
            return (path, nodes_expanded)

        if depth >= max_depth:
            continue

        if current in visited:
            continue

        visited.add(current)
        nodes_expanded += 1

        # نعكس الجيران عند الدفع للـ stack للحفاظ على ترتيب استكشاف منطقي
        for next_state, action in reversed(get_neighbors(current)):
            if next_state not in visited:
                stack.append((next_state, path + [(action, next_state)], depth + 1))

    return None


if __name__ == "__main__":
    # حالة ابتدائية قريبة من الهدف لتجربة DFS بسرعة
    start: State = (1, 2, 3, 4, 5, 6, 0, 7, 8)
    max_depth = 20

    print("Initial State:")
    print_board(start)

    result = dfs_8_puzzle(start, max_depth=max_depth)

    if result is None:
        print(f"لم يتم العثور على حل ضمن العمق الأقصى {max_depth}.")
    else:
        path, expanded = result
        print(f"تم إيجاد حل في {len(path)} خطوة (عدد العقد المتوسع منها: {expanded})\n")
        for step_num, (action, state) in enumerate(path, start=1):
            print(f"Step {step_num}: {action}")
            print_board(state)
