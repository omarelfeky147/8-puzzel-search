# -*- coding: utf-8 -*-
"""
Created on Fri Dec 25 23:19:08 2026

@author: Best By
"""

"""
Combined 8-puzzle search project (Unified GUI for ALL 6 algorithms).
All 6 algorithms solve the same 8-puzzle:
Start = ((1, 2, 3), (4, 0, 6), (7, 5, 8))
Goal  = ((1, 2, 3), (4, 5, 6), (7, 8, 0))
"""

import heapq
import tkinter as tk
from collections import deque
from itertools import count


# =====================================================================
# puzzle.py
# =====================================================================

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


# =====================================================================
# bfs.py
# =====================================================================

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


# =====================================================================
# ucs.py
# =====================================================================

def uniform_cost_search(start_state):
    if start_state == GOAL_STATE:
        return [], [start_state], 0

    priority_queue = []
    counter = count()
    heapq.heappush(priority_queue, (0, next(counter), start_state))

    came_from = {}
    cost_so_far = {start_state: 0}
    explored = set()
    explored_nodes = 0

    while priority_queue:
        current_cost, _, current_state = heapq.heappop(priority_queue)

        if current_cost != cost_so_far[current_state]:
            continue
        if current_state in explored:
            continue

        explored.add(current_state)
        explored_nodes += 1

        if current_state == GOAL_STATE:
            actions, states = reconstruct_path(came_from, current_state)
            return actions, states, explored_nodes

        for action, neighbor in get_neighbors(current_state):
            new_cost = current_cost + 1
            if new_cost < cost_so_far.get(neighbor, float("inf")):
                cost_so_far[neighbor] = new_cost
                came_from[neighbor] = (current_state, action)
                heapq.heappush(
                    priority_queue,
                    (new_cost, next(counter), neighbor)
                )

    return None, None, explored_nodes


# =====================================================================
# dfs.py
# =====================================================================

DFS_GOAL = (1, 2, 3, 4, 5, 6, 7, 8, 0)
DFS_MOVES = [("Up", -1, 0), ("Down", 1, 0), ("Left", 0, -1), ("Right", 0, 1)]


def print_board(state):
    for i in range(0, 9, 3):
        print(" ".join("." if x == 0 else str(x) for x in state[i:i + 3]))
    print("-" * 9)


def dfs_neighbors(state):
    z = state.index(0)
    r, c = divmod(z, 3)
    for name, dr, dc in DFS_MOVES:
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
        if state == DFS_GOAL:
            return moves, path, expanded
        if depth >= max_depth or state in visited:
            continue

        visited.add(state)
        expanded += 1

        for name, nxt in reversed(list(dfs_neighbors(state))):
            if nxt not in visited:
                stack.append((nxt, moves + [name], path + [nxt], depth + 1))

    return None, [], expanded


# =====================================================================
# greedy.py
# =====================================================================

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
                heapq.heappush(priority_queue, (heuristic(child), child))

    return None, explored_nodes


# =====================================================================
# astar.py
# =====================================================================

def astar_solve(start_state):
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


# =====================================================================
# bidirectional.py  -> now solves the SAME 8-puzzle (1..8 ordering)
# =====================================================================

def build_bidirectional_path(parent_start, parent_end, meet):
    """Reconstruct path from start -> meet -> goal."""
    path_start = []
    cur = meet
    while cur is not None:
        path_start.append(cur)
        cur = parent_start[cur]
    path_start.reverse()

    path_end = []
    cur = parent_end[meet]
    while cur is not None:
        path_end.append(cur)
        cur = parent_end[cur]

    return path_start + path_end


def expand_level_8puzzle(queue, own_parents, other_parents):
    """Expand one full BFS level on the 8-puzzle. Returns meet state or None."""
    for _ in range(len(queue)):
        state = queue.popleft()
        for _, child in get_neighbors(state):
            if child not in own_parents:
                own_parents[child] = state
                if child in other_parents:
                    return child
                queue.append(child)
    return None


def bidirectional_bfs(start_state, goal_state=GOAL_STATE):
    """
    Bidirectional BFS for the 8-puzzle.
    Returns (path_states, explored_count) just like the original function.
    """
    if start_state == goal_state:
        return [start_state], 1

    q_start = deque([start_state])
    q_end = deque([goal_state])
    parent_start = {start_state: None}
    parent_end = {goal_state: None}
    explored = 0

    while q_start and q_end:
        if len(q_start) <= len(q_end):
            explored += len(q_start)
            meet = expand_level_8puzzle(q_start, parent_start, parent_end)
        else:
            explored += len(q_end)
            meet = expand_level_8puzzle(q_end, parent_end, parent_start)

        if meet is not None:
            path = build_bidirectional_path(parent_start, parent_end, meet)
            return path, explored

    return [], explored


# =====================================================================
# Unified GUI for ALL 6 algorithms (Driver 4_5870806344684019651)
# =====================================================================

def main_unified_gui():
    puzzle_start = (
        (1, 2, 3),
        (4, 0, 6),
        (7, 5, 8),
    )

    if not is_solvable(puzzle_start):
        print("This puzzle is not solvable.")
        return

    CELL = 80
    CANVAS_W = 3 * CELL
    CANVAS_H = 3 * CELL

    root = tk.Tk()
    root.title("8-Puzzle Solver GUI - All 6 Algorithms")

    canvas = tk.Canvas(root, width=CANVAS_W, height=CANVAS_H, bg="white")
    canvas.pack(padx=10, pady=10)

    info_label = tk.Label(root, text="Choose an algorithm (1-6):",
                          font=("Arial", 11, "bold"))
    info_label.pack(pady=2)

    detail_label = tk.Label(root, text="", wraplength=400)
    detail_label.pack(pady=2)

    moves_label = tk.Label(root, text="", wraplength=400, fg="darkblue")
    moves_label.pack(pady=2)

    def draw_puzzle(state):
        canvas.delete("all")
        for r in range(3):
            for c in range(3):
                val = state[r][c]
                x0, y0 = c * CELL, r * CELL
                x1, y1 = x0 + CELL, y0 + CELL
                color = "lightgray" if val == 0 else "white"
                canvas.create_rectangle(x0, y0, x1, y1, fill=color, outline="black", width=2)
                if val != 0:
                    canvas.create_text(
                        x0 + CELL / 2,
                        y0 + CELL / 2,
                        text=str(val),
                        font=("Arial", 28, "bold")
                    )

    def animate_puzzle(states, index=0):
        if index >= len(states):
            return
        draw_puzzle(states[index])
        if index + 1 < len(states):
            root.after(300, lambda: animate_puzzle(states, index + 1))

    def run_algo(choice):
        detail_label.config(text="Running...")
        moves_label.config(text="")
        root.update_idletasks()

        actions = []
        states = None
        explored = 0
        name = ""

        if choice == "1":
            actions, states, explored = breadth_first_search(puzzle_start)
            name = "BFS"
        elif choice == "2":
            actions, states, explored = uniform_cost_search(puzzle_start)
            name = "UCS"
        elif choice == "3":
            flat = puzzle_start[0] + puzzle_start[1] + puzzle_start[2]
            actions, states, explored = solve_dfs(flat)
            if states:
                states = [(s[0:3], s[3:6], s[6:9]) for s in states]
            if actions is None:
                actions = []
            name = "DFS"
        elif choice == "4":
            def get_children(state):
                return [s for _, s in get_neighbors(state)]
            path, explored_list = greedy_search(
                puzzle_start, GOAL_STATE, get_children, manhattan_distance
            )
            states = path
            actions = []
            explored = len(explored_list)
            name = "Greedy"
        elif choice == "5":
            actions, states, explored = astar_solve(puzzle_start)
            name = "A*"
        elif choice == "6":
            states, explored = bidirectional_bfs(puzzle_start, GOAL_STATE)
            # Build action names between consecutive states
            actions = []
            if states:
                for i in range(len(states) - 1):
                    for act, nxt in get_neighbors(states[i]):
                        if nxt == states[i + 1]:
                            actions.append(act)
                            break
            name = "Bidirectional BFS"
        else:
            return

        if not states:
            detail_label.config(text=f"{name}: No solution found")
            return

        steps = len(states) - 1
        detail_label.config(text=f"{name} | Steps: {steps} | Explored: {explored}")
        if actions:
            moves_label.config(text="Moves: " + " -> ".join(actions))
        else:
            moves_label.config(text="")
        animate_puzzle(states)

    btn_frame = tk.Frame(root)
    btn_frame.pack(pady=8)

    buttons = [
        ("1. BFS", "1"),
        ("2. UCS", "2"),
        ("3. DFS", "3"),
        ("4. Greedy", "4"),
        ("5. A*", "5"),
        ("6. Bidirectional", "6"),
    ]

    for text, val in buttons:
        tk.Button(
            btn_frame,
            text=text,
            width=13,
            command=lambda v=val: run_algo(v)
        ).pack(side="left", padx=3)

    draw_puzzle(puzzle_start)
    root.mainloop()


# =====================================================================
# Entry point
# =====================================================================

if __name__ == "__main__":
    main_unified_gui()