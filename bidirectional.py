import tkinter as tk
from collections import deque

# --- 1. Unified Bidirectional BFS Logic ---
def build_bidirectional_path(parent_start, parent_end, meet):
    path_start, cur = [], meet
    while cur is not None:
        path_start.append(cur)
        cur = parent_start[cur]
    path_start.reverse()

    path_end, cur = [], parent_end[meet]
    while cur is not None:
        path_end.append(cur)
        cur = parent_end[cur]

    full_path = path_start + path_end
    return full_path


def get_children(state, maze):
    """Return valid neighbor states for a given state (unified helper)."""
    rows, cols = len(maze), len(maze[0])
    r, c = state
    children = []
    for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
        nr, nc = r + dr, c + dc
        if 0 <= nr < rows and 0 <= nc < cols and maze[nr][nc] == 0:
            children.append((nr, nc))
    return children


def expand_level(maze, queue, own_parents, other_parents):
    """Expand one full level of BFS. Returns meet state or None."""
    for _ in range(len(queue)):
        state = queue.popleft()
        for child in get_children(state, maze):
            if child not in own_parents:
                own_parents[child] = state
                if child in other_parents:
                    return child
                queue.append(child)
    return None


def bidirectional_bfs(start_state, goal_state, maze):
    """
    Unified search signature: (start_state, goal_state) -> (path, explored_count)
    """
    if start_state == goal_state:
        return [start_state], 1

    q_start, q_end = deque([start_state]), deque([goal_state])
    parent_start = {start_state: None}
    parent_end = {goal_state: None}
    explored = 0

    while q_start and q_end:
        if len(q_start) <= len(q_end):
            explored += len(q_start)
            meet = expand_level(maze, q_start, parent_start, parent_end)
        else:
            explored += len(q_end)
            meet = expand_level(maze, q_end, parent_end, parent_start)

        if meet is not None:
            path = build_bidirectional_path(parent_start, parent_end, meet)
            return path, explored

    return [], explored


# --- 2. Maze & UI ---
maze = [
    [0, 0, 0, 0, 0],
    [0, 1, 1, 1, 0],
    [0, 0, 0, 1, 0],
    [1, 1, 0, 0, 0],
    [0, 0, 0, 1, 0],
]

START, END = (0, 0), (4, 4)
CELL_SIZE = 60

root = tk.Tk()
root.title("Bidirectional BFS")

canvas = tk.Canvas(root, width=len(maze[0]) * CELL_SIZE, height=len(maze) * CELL_SIZE)
canvas.pack(padx=10, pady=10)
status = tk.Label(root, text="Click cells to toggle walls, then click Solve")
status.pack()


def draw_grid(path=None):
    if path is None:
        path = []
    canvas.delete("all")
    for r in range(len(maze)):
        for c in range(len(maze[0])):
            color = "black" if maze[r][c] == 1 else "white"
            if (r, c) in path:
                color = "lightblue"
            if (r, c) == START:
                color = "green"
            if (r, c) == END:
                color = "red"
            canvas.create_rectangle(
                c * CELL_SIZE, r * CELL_SIZE,
                (c + 1) * CELL_SIZE, (r + 1) * CELL_SIZE,
                fill=color, outline="gray"
            )


def toggle_wall(event):
    r, c = event.y // CELL_SIZE, event.x // CELL_SIZE
    if (r, c) not in (START, END):
        maze[r][c] = 1 - maze[r][c]
        draw_grid()


def solve():
    path, explored = bidirectional_bfs(START, END, maze)
    draw_grid(path)
    if path:
        steps = len(path) - 1
        status.config(text=f"Shortest Path: {steps} steps | Explored: {explored} nodes")
    else:
        status.config(text=f"No path found! | Explored: {explored} nodes")


canvas.bind("<Button-1>", toggle_wall)
tk.Button(root, text="Find Shortest Path", command=solve).pack(pady=5)

draw_grid()
root.mainloop()
