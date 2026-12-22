import hashlib, bisect
from collections import Counter, defaultdict

def h(key): return int(hashlib.md5(str(key).encode()).hexdigest(),16)

class Ring:
    def __init__(self,nodes,vnodes=50):
        self.vnodes=vnodes; self.ring=[]; self.nodes=[]
        for n in nodes: self.add(n)
    def add(self,node):
        self.nodes.append(node)
        for i in range(self.vnodes): bisect.insort(self.ring,(h(f"{node}#{i}"),node))
    def owner(self,key):
        pos=bisect.bisect_left(self.ring,(h(key),chr(0x10FFFF)))
        return self.ring[pos%len(self.ring)][1]
    def distribution(self,keys): return Counter(self.owner(k) for k in keys)
    def moved_fraction(self,keys,new_node):
        before={k:self.owner(k) for k in keys}; self.add(new_node)
        return sum(before[k]!=self.owner(k) for k in keys)/len(keys)

def modulo_moved(keys,old,new): return sum(h(k)%old!=h(k)%new for k in keys)/len(keys)
def hotspot_report(keys):
    c=Counter(keys); total=sum(c.values()); top,top_n=c.most_common(1)[0]
    return {"top_key":top,"share":round(top_n/total,3),"hot":top_n/total>0.25}

class KV:
    def __init__(self): self.d={}
    def put(self,k,v): self.d[k]=v
    def get(self,k): return self.d.get(k)
class Documents:
    def __init__(self): self.d={}
    def put(self,doc): self.d[doc["id"]]=dict(doc)
    def get(self,i): return self.d.get(i)
class WideColumn:
    def __init__(self): self.partitions=defaultdict(list)
    def put(self,partition,sort_key,value):
        rows=self.partitions[partition]; rows.append((sort_key,value)); rows.sort(reverse=True)
    def latest(self,partition,n): return self.partitions[partition][:n]
class Graph:
    def __init__(self): self.edges=defaultdict(set)
    def link(self,a,b): self.edges[a].add(b); self.edges[b].add(a)
    def friends_of_friends(self,a):
        out=set()
        for f in self.edges[a]: out|=self.edges[f]
        return sorted(out-{a}-self.edges[a])

def choose_store(connected=False,known_access=False,flexible_shape=False,graph_walk=False,massive_writes=False):
    if graph_walk: return "graph"
    if massive_writes and known_access: return "wide-column"
    if flexible_shape and known_access: return "document"
    if known_access and not connected: return "key-value"
    return "sql"

def demo():
    keys=[f"user-{i}" for i in range(4000)]
    ring=Ring(["shard-a","shard-b","shard-c","shard-d"])
    print("distribution:",dict(sorted(ring.distribution(keys).items())))
    print("consistent hashing moved fraction adding 5th:",round(ring.moved_fraction(keys,"shard-e"),3))
    print("modulo moved fraction 4 to 5:",round(modulo_moved(keys,4,5),3))
    print("hotspot:",hotspot_report(["celebrity"]*600+[f"user-{i}" for i in range(400)]))
    kv=KV(); kv.put("session:7",{"user":"Asha"}); print("kv:",kv.get("session:7"))
    docs=Documents(); docs.put({"id":"laptop-1","screen":14}); docs.put({"id":"shirt-1","fabric":"cotton"})
    print("documents:",docs.get("laptop-1"),docs.get("shirt-1"))
    wc=WideColumn()
    for i in range(5): wc.put("chat-9",i,f"message-{i}")
    print("wide-column latest 3:",wc.latest("chat-9",3))
    g=Graph(); g.link("Asha","Ben"); g.link("Ben","Cara"); g.link("Asha","Dev")
    print("friends of friends:",g.friends_of_friends("Asha"))
    print("store choices:",choose_store(connected=True),choose_store(known_access=True),choose_store(graph_walk=True))
if __name__=="__main__": demo()
