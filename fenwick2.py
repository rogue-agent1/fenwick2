#!/usr/bin/env python3
"""Fenwick tree (BIT) with range operations — zero deps."""
class Fenwick:
    def __init__(self, n): self.n=n; self.tree=[0]*(n+1)
    def update(self, i, delta):
        i+=1
        while i<=self.n: self.tree[i]+=delta; i+=i&(-i)
    def query(self, i):
        i+=1; s=0
        while i>0: s+=self.tree[i]; i-=i&(-i)
        return s
    def range_query(self, l, r): return self.query(r)-(self.query(l-1) if l>0 else 0)
    @classmethod
    def from_array(cls, arr):
        f=cls(len(arr))
        for i,v in enumerate(arr): f.update(i,v)
        return f

def test():
    f=Fenwick.from_array([1,2,3,4,5])
    assert f.query(4)==15; assert f.range_query(1,3)==9
    f.update(2,5); assert f.range_query(1,3)==14
    print("All tests passed!")
if __name__=="__main__": test()
