queens(N, Qs) :- numlist(1, N, L), permutation(L, Qs), safe(Qs).
safe([]).
safe([Q|Qs]) :- no_attack(Q, Qs, 1), safe(Qs).
no_attack(_, [], _).
no_attack(Q, [R|Rs], D) :- abs(Q-R) =\= D, D2 is D+1, no_attack(Q, Rs, D2).
main :- queens(8, Qs), !, writeln(Qs).
