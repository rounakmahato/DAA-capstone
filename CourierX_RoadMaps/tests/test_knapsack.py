from algorithms.knapsack import knapsack_2d
def test_capacity():
    p=[dict(parcel_id='a',weight=2,volume=2,priority='High',deadline=''),
       dict(parcel_id='b',weight=3,volume=3,priority='Critical',deadline='')]
    r=knapsack_2d(p,3,3)
    assert [x['parcel_id'] for x in r.selected]==['b']
    assert r.total_weight<=3 and r.total_volume<=3
