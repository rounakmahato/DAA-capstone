from algorithms.routing import nearest_neighbor, two_opt, route_distance
def test_route_closes():
    nodes=['D','A','B']
    dist={(a,b):abs(ord(a)-ord(b)) for a in nodes for b in nodes if a!=b}
    r=nearest_neighbor(nodes,'D',dist)
    assert r[0]=='D' and r[-1]=='D' and set(r[1:-1])=={'A','B'}
    assert route_distance(two_opt(r,dist),dist)<=route_distance(r,dist)+1e-9
