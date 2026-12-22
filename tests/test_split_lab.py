from split_lab import *
def test_ring_owner_stable():
    r=Ring(["a","b","c"]); assert r.owner("user-1")==r.owner("user-1")
def test_adding_node_moves_minority():
    keys=[f"k{i}" for i in range(2000)]; r=Ring(["a","b","c","d"])
    assert r.moved_fraction(keys,"e")<0.4
def test_modulo_moves_majority():
    keys=[f"k{i}" for i in range(2000)]; assert modulo_moved(keys,4,5)>0.6
def test_hotspot_detected():
    assert hotspot_report(["x"]*80+["y"]*20)["hot"] is True
    assert hotspot_report(["x","y","z","w"])["hot"] is False
def test_kv_and_documents():
    kv=KV(); kv.put("s",1); assert kv.get("s")==1
    d=Documents(); d.put({"id":"1","screen":14}); assert d.get("1")["screen"]==14
def test_wide_column_latest():
    wc=WideColumn()
    for i in range(4): wc.put("chat",i,str(i))
    assert wc.latest("chat",2)==[(3,"3"),(2,"2")]
def test_graph_walk():
    g=Graph(); g.link("a","b"); g.link("b","c"); assert g.friends_of_friends("a")==["c"]
def test_choose_store_defaults_sql():
    assert choose_store(connected=True)=="sql"; assert choose_store(graph_walk=True)=="graph"
