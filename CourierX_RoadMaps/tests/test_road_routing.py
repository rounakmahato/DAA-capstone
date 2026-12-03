from core.road_routing import get_osrm_route

class FakeResponse:
    def raise_for_status(self): pass
    def json(self):
        return {"code":"Ok","routes":[{"distance":12500,"duration":1800,
                "geometry":{"coordinates":[[77.2,28.6],[77.21,28.61]]}}]}

def test_osrm_response(monkeypatch):
    import core.road_routing as rr
    monkeypatch.setattr(rr.requests, "get", lambda *a, **k: FakeResponse())
    result=get_osrm_route([{"latitude":28.6,"longitude":77.2},
                           {"latitude":28.61,"longitude":77.21}])
    assert result["distance_km"] == 12.5
    assert result["duration_minutes"] == 30
