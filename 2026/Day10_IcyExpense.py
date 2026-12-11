import argparse, re, heapq # Doing this means I have 200 lines, geez this was a difficult one.
from collections import deque
from itertools import count

INF = 1e9 # The base cost

def bfs(starts,A):
    """
    Calculate distances from one or more starting cells using a breadth first search
    """
    d=[INF]*len(A); q=deque(starts)
    for x in starts: d[x]=0
    while q:
        x=q.popleft()
        for y in A[x]:
            if d[y]==INF:
                d[y]=d[x]+1
                q.append(y)
    return d

def assign(a):
    """
    Find the minimum-cost assignment using the Hungarian algorithm
    """

    n=len(a); u=[0]*(n+1); v=u[:]; p=u[:]; w=u[:]
    for i in range(1,n+1):
        p[0]=i; j=0; z=[INF]*(n+1); used=[0]*(n+1)
        while True:
            used[j]=1; x=p[j]; delta = INF
            for k in range(1,n+1):
                if not used[k]:
                    t=a[x-1][k-1]-u[x]-v[k]
                    if t<z[k]: z[k]=t; w[k]=j
                    if z[k]<delta: delta=z[k]; j1=k
            for k in range(n+1):
                if used[k]: u[p[k]]+=delta; v[k]-=delta
                else: z[k]-=delta
            j=j1
            if not p[j]: break
        while j:
            k=w[j]; p[j]=p[k]; j=k
    r=[0]*n
    for j in range(1,n+1): r[p[j]-1]=j-1
    return r

def paths(S,G,D,A,C,serial):
    """
    Find the cheapest paths under CBS constraints
    """
    all_paths=[]; costs=[]

    for i,s in enumerate(S):
        vc,ec=C[i]
        end=max([t for _,t in vc]+[t for _,_,t in ec]+[0])+len(A)

        for j,g in enumerate(G):
            q=[(D[j][s],0,next(serial),s,0)]
            prev={}; best={(s,0):0}; path=None

            while q:
                _,cost,_,x,t=heapq.heappop(q)
                st=x,t
                if cost!=best[st]: continue

                if x==g:
                    if not any(c==g and T>t for c,T in vc):
                        path=[x]
                        while st in prev:
                            st=prev[st]
                            path.append(st[0])
                        break
                    continue
                if t>=end: continue

                for y in A[x]:
                    nt=t+1; ns=y,nt
                    if ns in best or ns in vc or (x,y,nt) in ec or D[j][y]==INF: continue
                    best[ns]=cost+1
                    prev[ns]=st
                    heapq.heappush(q,(cost+1+D[j][y],cost+1,next(serial),y,nt))

            all_paths.append(path)
            costs.append(len(path)-1 if path else INF)

    n=len(G)
    m=assign([costs[i*n:(i+1)*n] for i in range(len(S))])
    P=[all_paths[i*n+j] for i,j in enumerate(m)]

    return sum(len(p)-1 for p in P),P

def solve(S,G,A):
    """
    Find optimal independent paths using conflict-based search
    """
    D=[bfs([g],A) for g in G]; serial=count()
    C=tuple((frozenset(),frozenset()) for _ in S)
    first=paths(S,G,D,A,C,serial)
    q=[(first[0],next(serial),C,first[1])]; seen={C}

    while q:
        _,_,C,P=heapq.heappop(q)
        hit=None

        for t in range(max(map(len,P))):
            pos=[p[min(t,len(p)-1)] for p in P]
            for i in range(len(S)):
                for j in range(i+1,len(S)):
                    a,b=pos[i],pos[j]
                    if a==b:
                        hit=(i,j,a,t,None)
                        break
                    if t and P[i][min(t-1,len(P[i])-1)]==b and P[j][min(t-1,len(P[j])-1)]==a:
                        hit=(i,j,a,t,b)
                        break
                if hit: break
            if hit: break

        if hit is None: return P

        i,j,a,t,b=hit
        for k,cell in ((i,a),(j,a)) if b is None else ((i,b),(j,a)):
            c=list(C); v,e=c[k]
            c[k]=(v|{(cell,t)},e) if b is None else (v,e|{(cell,a,t)} if k==i else e|{(a,cell,t)})
            c=tuple(c)

            if c in seen: continue
            seen.add(c)
            n=paths(S,G,D,A,c,serial)
            if n: heapq.heappush(q,(n[0],next(serial),c,n[1]))

def synchronise(S,G,A,W):
    """
    Find the shortest common instruction sequence using A*
    """
    D=bfs(G,A); start=tuple(sorted(S)); goals=set(G); serial=count()
    best={start:0}; prev={}; q=[(max(D[x] for x in start),0,next(serial),start)]

    while q:
        _,cost,_,P=heapq.heappop(q)
        if cost!=best[P]: continue

        if all(x in goals for x in P):
            out=[]
            while P in prev:
                P,ch=prev[P]
                out.append(ch)
            return "".join(out[::-1])

        for d,ch in ((-W,"U"),(W,"D"),(-1,"L"),(1,"R")):
            Q=tuple(sorted(x+d if x+d in A[x] and x+d not in P else x for x in P))
            new=cost+1
            if Q==P or len(set(Q))<len(Q) or new>=best.get(Q,INF): continue
            best[Q]=new; prev[Q]=(P,ch)
            heapq.heappush(q,(new+max(D[x] for x in Q),new,next(serial),Q))

def main():
    """
    This is where the magic happens. This is python-callable
    """
    
    maps=argparse.ArgumentParser(description="The region maps for the robots")
    maps.add_argument("file", help="This should be a plain text file containing the maps")
    maps.add_argument("--Workings",action="store_true")
    args=maps.parse_args()
    totals=[1,1]
    if not args.Workings:
        print("This will take a number of seconds. To see the workings, rerun with --Workings.")

    for k,b in enumerate(re.split(r"\n\s*\n",open(args.file).read().strip()),1):
        R=[x.strip() for x in b.splitlines() if x.strip()]
        H,W=len(R),len(R[0]); S=[]; G=[]; A=[[] for _ in range(H*W)]

        for r in range(H):
            for c in range(W):
                x=r*W+c
                if R[r][c]=="#": continue
                if R[r][c]=="@": S.append(x)
                if R[r][c]=="S": G.append(x)
                for dr,dc in ((-1,0),(1,0),(0,-1),(0,1)):
                    y,z=r+dr,c+dc
                    if 0<=y<H and 0<=z<W and R[y][z]!="#": A[x].append(y*W+z)

        P=solve(S,G,A); shared=synchronise(S,G,A,W)
        total=sum(len(p)-1 for p in P)
        totals[0]*=total; totals[1]*=len(shared)

        if args.Workings:
            D={-W:"U",W:"D",-1:"L",1:"R"}
            print(f"\nRegion {k} (independent)")
            for i,p in enumerate(P):
                print(f"Robot {i+1}: "+"".join(D[y-x] for x,y in zip(p,p[1:])))
            print("Total:",total)
            print(f"\nRegion {k} (shared instructions)\nInstructions: {shared}")
            print("Total:",len(shared))
    print("\nIndependent product (solution to pt 1):",totals[0])
    print("Shared-instruction product (solution to pt 2):",totals[1])

if __name__=="__main__":
    main()