marks(amit, 88). marks(neha, 62). marks(ravi, 28).
result(S, topper)  :- marks(S, M), M >= 75.
result(S, average) :- marks(S, M), M >= 40, M < 75.
result(S, fail)    :- marks(S, M), M < 40.
main :- forall(result(S, R), writeln(S-R)).
