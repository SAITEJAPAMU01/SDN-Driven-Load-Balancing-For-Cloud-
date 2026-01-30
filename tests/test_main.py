import pytest
import math
from sdn_logic import get_distance_flag, build_graph, choose_load_balanced_shortest_path


def test_get_distance_flag_true():
    iot_x = [100]
    iot_y = [100]
    assert get_distance_flag(iot_x, iot_y, 120, 120, thresh=40) is True


def test_get_distance_flag_false():
    iot_x = [0]
    iot_y = [0]
    assert get_distance_flag(iot_x, iot_y, 200, 200, thresh=50) is False


def test_build_graph_edges():
    nodes = [[0, 0], [0, 100], [200, 0]]
    G = build_graph(nodes, threshold=150)
    # node '0' should be connected to '1' but not to '2'
    assert G.has_edge('0', '1')
    assert not G.has_edge('0', '2')


def test_choose_load_balanced_shortest_path_no_path():
    # disconnected nodes
    nodes = [[0, 0], [1000, 1000]]
    result = choose_load_balanced_shortest_path(nodes, 0, 1, seed=42)
    assert result['chosen_path'] is None
    assert result['paths'] == []


def test_choose_load_balanced_shortest_path_deterministic():
    # three-node line: 0-1-2, shortest path from 0 to 2 is [0,1,2]
    nodes = [[0, 0], [50, 0], [100, 0]]
    result = choose_load_balanced_shortest_path(nodes, 0, 2, seed=0)
    assert result['chosen_path'] == [0, 1, 2]
    assert len(result['paths']) >= 1
    for p in result['paths']:
        assert isinstance(p['load'], float)
