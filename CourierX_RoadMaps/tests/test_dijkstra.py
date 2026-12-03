from algorithms.dijkstra import dijkstra, reconstruct_path
def test_path():
    g={'A':{'B':2,'C':8},'B':{'A':2,'C':1},'C':{'A':8,'B':1}}
    d,p=dijkstra(g,'A')
    assert d['C']==3
    assert reconstruct_path(p,'C')==['A','B','C']
