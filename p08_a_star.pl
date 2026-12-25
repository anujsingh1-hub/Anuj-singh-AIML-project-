edge(s,a,1). edge(s,b,4). edge(a,b,2). edge(a,c,5). edge(a,g,12). edge(b,c,2). edge(c,g,3).
h(s,7). h(a,6). h(b,4). h(c,2). h(g,0).
% frontier: F-node(G, ReversedPath), lowest F = G + H first
astar([_-node(C,[g|P])|_], Path, C) :- !, reverse([g|P], Path).
astar([_-node(C,[N|P])|Rest], Path, Cost) :-
    findall(F-node(C2,[M,N|P]),
            (edge(N,M,W), \+ memberchk(M,[N|P]), h(M,H), C2 is C+W, F is C2+H), New),
    append(Rest, New, All), keysort(All, Sorted), astar(Sorted, Path, Cost).
main :- h(s,H), astar([H-node(0,[s])], P, C), writeln(path=P), writeln(cost=C).
