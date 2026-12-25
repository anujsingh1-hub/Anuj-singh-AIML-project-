app([], L, L).
app([H|T], L, [H|R]) :- app(T, L, R).
rev([], []).
rev([H|T], R) :- rev(T, RT), app(RT, [H], R).
mem(X, [X|_]).
mem(X, [_|T]) :- mem(X, T).
len([], 0).
len([_|T], N) :- len(T, M), N is M+1.
main :- app([1,2], [3,4], A), writeln(A), rev(A, R), writeln(R),
        (mem(3, A) -> writeln(found) ; writeln(not_found)),
        len(A, N), writeln(length=N).
