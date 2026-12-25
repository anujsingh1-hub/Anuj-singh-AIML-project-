% maximise f(x) = -(x-3)^2 + 9
f(X, Y) :- Y is -(X-3)*(X-3) + 9.
climb(X, Step, Best) :-
    L is X-Step, R is X+Step, f(X, Y), f(L, YL), f(R, YR),
    (  YR > Y -> climb(R, Step, Best)
    ;  YL > Y -> climb(L, Step, Best)
    ;  Best = X ).
main :- climb(0.0, 0.5, X), f(X, Y), writeln(best_x=X), writeln(value=Y).
