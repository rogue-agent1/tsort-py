#!/usr/bin/env python3
"""Topological sort from pairs."""
import sys,argparse,collections
def main():
    p=argparse.ArgumentParser();p.add_argument("file",nargs="?")
    a=p.parse_args();graph=collections.defaultdict(set);nodes=set();indeg=collections.Counter()
    for line in (open(a.file) if a.file else sys.stdin):
        parts=line.strip().split()
        if len(parts)>=2:
            graph[parts[0]].add(parts[1]);nodes.update(parts[:2]);indeg[parts[1]]+=0;indeg[parts[0]]+=0
            indeg[parts[1]]+=1
    q=collections.deque([n for n in nodes if indeg[n]==0]);order=[]
    while q:
        n=q.popleft();order.append(n)
        for v in graph[n]:
            indeg[v]-=1
            if indeg[v]==0: q.append(v)
    if len(order)!=len(nodes): print("cycle detected",file=sys.stderr)
    for n in order: print(n)
if __name__=="__main__": main()
