edge(s,a,1). edge(s,b,4). edge(a,b,2). edge(a,c,5). edge(a,g,12). edge(b,c,2). edge(c,g,3).
h(s,7). h(a,6). h(b,4). h(c,2). h(g,0).
% frontier: H-ReversedPath, lowest heuristic expanded first
search([_-[g|P]|_], Path) :- !, reverse([g|P], Path).
search([_-[N|P]|Rest], Path) :-
    findall(H-[M,N|P], (edge(N,M,_), \+ memberchk(M,[N|P]), h(M,H)), New),
    append(Rest, New, All), keysort(All, Sorted), search(Sorted, Path).
main :- h(s,H), search([H-[s]], P), writeln(path=P).
