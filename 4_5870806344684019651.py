from puzzle import GOAL_STATE, get_neighbors, is_solvable, manhattan_distance
from bfs import breadth_first_search
from ucs import uniform_cost_search
from dfs import solve_dfs
from greedy import greedy_search
from astar import solve as astar_solve

start = (
    (1, 2, 3),
    (4, 0, 6),
    (7, 5, 8),
)

if not is_solvable(start):
    print("This puzzle is not solvable.")
    exit()

print("1. BFS")
print("2. UCS")
print("3. DFS")
print("4. Greedy")
print("5. A*")
choice = input("Choose algorithm (1-5): ")

if choice == "1":
    actions, states, explored = breadth_first_search(start)
    print("Steps:", len(actions))
    print("Explored:", explored)
    print("Moves:", actions)

elif choice == "2":
    actions, states, explored = uniform_cost_search(start)
    print("Steps:", len(actions))
    print("Explored:", explored)
    print("Moves:", actions)

elif choice == "3":
    flat = start[0] + start[1] + start[2]
    actions, states, explored = solve_dfs(flat)
    print("Steps:", len(actions))
    print("Explored:", explored)
    print("Moves:", actions)

elif choice == "4":
    def get_children(state):
        return [s for action, s in get_neighbors(state)]

    path, explored = greedy_search(start, GOAL_STATE, get_children, manhattan_distance)
    print("Steps:", len(path) - 1)
    print("Explored:", len(explored))

elif choice == "5":
    actions, states, explored = astar_solve(start)
    print("Steps:", len(actions))
    print("Explored:", explored)
    print("Moves:", actions)

else:
    print("Invalid choice")