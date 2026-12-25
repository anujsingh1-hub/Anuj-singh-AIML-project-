% f has a local peak (x=2, value 4) and a global peak (x=8, value 9)
f(X, Y) :- Y is max(4 - (X-2)^2, 9 - (X-8)^2).
neighbour(X, N) :- random_member(D, [-1, 1]), N is min(10, max(0, X+D)).
hill(X, Best) :- f(X, Y), (member(D, [-1,1]), N is X+D, f(N, Z), Z > Y -> hill(N, Best) ; Best = X).
anneal(_, T, Best, Best) :- T < 0.1, !.
anneal(X, T, Best, Result) :-
    neighbour(X, N), f(X, Y), f(N, Z), D is Z-Y,
    ( (D > 0 ; random_float < exp(D/T)) -> Next = N ; Next = X ),
    f(Next, V), f(Best, B), (V > B -> Best2 = Next ; Best2 = Best),
    T2 is T*0.99, anneal(Next, T2, Best2, Result).
main :- hill(1, H), writeln(hill_climbing_x=H),
        anneal(1, 100.0, 1, S), writeln(simulated_annealing_x=S).
