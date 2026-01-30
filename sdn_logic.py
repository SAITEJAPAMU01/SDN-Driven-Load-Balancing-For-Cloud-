import math
import random
import networkx as nx


def get_distance_flag(iot_x, iot_y, x1, y1, thresh=60):
    for i in range(len(iot_x)):
        dist = math.sqrt((iot_x[i] - x1) ** 2 + (iot_y[i] - y1) ** 2)
        if dist < thresh:
            return True
    return False


def build_graph(nodes, threshold=150):
    G = nx.DiGraph()
    for i in range(len(nodes)):
        G.add_node(str(i))
    for i in range(len(nodes)):
        for j in range(len(nodes)):
            if i != j:
                list1 = nodes[i]
                list2 = nodes[j]
                dist = math.sqrt((list1[0] - list2[0]) ** 2 + (list1[1] - list2[1]) ** 2)
                if dist < threshold:
                    G.add_edge(str(i), str(j), weight=dist)
    return G


def choose_load_balanced_shortest_path(nodes, src, dest, seed=None):
    if seed is not None:
        random.seed(seed)
    G = build_graph(nodes)
    try:
        shortest_paths = list(nx.all_shortest_paths(G, str(src), str(dest)))
    except Exception:
        return {
            "paths": [],
            "chosen_path": None,
        }
    paths_info = []
    chosen_path = None
    less_load = float('inf')
    max_load = -float('inf')
    for path in shortest_paths:
        load = random.randint(5, len(nodes))
        load = load / len(nodes)
        paths_info.append({"path": [int(x) for x in path], "load": load})
        if load < less_load:
            max_load = less_load if less_load != float('inf') else load
            less_load = load
            chosen_path = [int(x) for x in path]
    return {"paths": paths_info, "chosen_path": chosen_path}
