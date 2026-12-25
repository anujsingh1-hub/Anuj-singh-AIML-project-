fact(0, 1).
fact(N, F) :- N > 0, M is N-1, fact(M, G), F is N*G.
fib(0, 0). fib(1, 1).
fib(N, F) :- N > 1, A is N-1, B is N-2, fib(A, X), fib(B, Y), F is X+Y.
main :- S is 12+5, D is 12-5, P is 12*5, Q is 12/5, writeln([S,D,P,Q]),
        fact(5, F), writeln(factorial=F),
        findall(X, (between(0, 9, I), fib(I, X)), L), writeln(fibonacci=L).
