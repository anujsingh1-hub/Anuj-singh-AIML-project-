% Student-course knowledge base: facts, rules, goals
student(amit). student(neha). student(ravi).
enrolled(amit, python). enrolled(neha, aiml). enrolled(ravi, aiml). enrolled(amit, aiml).
classmates(X, Y) :- enrolled(X, C), enrolled(Y, C), X \== Y.
main :- forall(enrolled(S, aiml), writeln(S)),
        setof(Y, classmates(amit, Y), L), writeln(classmates_of_amit-L).
