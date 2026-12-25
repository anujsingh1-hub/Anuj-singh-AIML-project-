edge(a,b). edge(a,c). edge(b,d). edge(c,e). edge(d,f). edge(e,f). edge(f,g).
% queue holds partial paths (stored reversed)
bfs([[Goal|P]|_], Goal, Path) :- !, reverse([Goal|P], Path).
bfs([[N|P]|Q], Goal, Path) :-
    findall([M,N|P], (edge(N, M), \+ memberchk(M, [N|P])), New),
    append(Q, New, Q2), bfs(Q2, Goal, Path).
main :- bfs([[a]], g, P), writeln(shortest_path=P).
