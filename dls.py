def dls(graph, start, goal, depth_limit):
    """
    Performs a Depth-Limited Search on a graph and returns detailed execution results.
    """
    stack = [[start, 0]]
    visited = set()
    path = []
    execution_steps = []
    goal_found = False
    cutoff_occurred = False

    while stack:
        node, depth = stack.pop()
        execution_steps.append({'node': node, 'depth': depth, 'action': 'visiting'})

        if node == goal:
            path.append(node)
            goal_found = True
            execution_steps.append({'node': node, 'depth': depth, 'action': 'goal_found'})
            break

        if node not in visited:
            visited.add(node)
            path.append(node)

            if depth < depth_limit:
                children = graph.get(node, [])
                execution_steps.append({'node': node, 'depth': depth, 'action': 'expanded'})
                for child in reversed(children):
                    stack.append([child, depth + 1])
            else:
                cutoff_occurred = True
                execution_steps.append({'node': node, 'depth': depth, 'action': 'cutoff'})

    # The 'path' variable correctly tracks the traversal order of visited nodes.
    # This provides a clear and ordered path, regardless of whether the goal was found.
    final_path = path

    return {
        'goal_found': goal_found,
        'cutoff_occurred': cutoff_occurred,
        'path': final_path,
        'execution_steps': execution_steps,
        'visited_nodes': list(visited),
        'depth_limit': depth_limit
    }


def dlsOrigin(graph, start, goal, depth_limit):
    stack = [[start, 0]]
    visited = set()
    result = []
    while stack:
        node, depth = stack.pop()
        if node == goal:
            print(f"Goal reached, depth={depth}")
            result.append(node)
            return result
        if node not in visited:
            visited.add(node)
            result.append(node)
            if depth <= depth_limit:
                new_depth = depth + 1
                for child in reversed(graph[node]):
                    stack.append([child, new_depth])
            else:
                print("Graph was cutoff as depth limit was reached")
                return None
    return None


if __name__ == "__main__":
    graph = {
        'A': ['B', 'C'],
        'B': ['D', 'E'],
        'C': ['F'],
        'D': ['H'],
        'E': ['F'],
        'F': [],
        'H': ['I'],
        'I': []
    }
    Result = dlsOrigin(graph, 'A', 'I', 2)
    if Result:
        print(Result)
    else:
        print("Goal could not be found")
