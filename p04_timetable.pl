% class(Subject, Faculty, Day, Time, Room)
class(aiml, sharma, monday, '10:00', r101).
class(python, verma, monday, '11:00', lab2).
class(dsa, gupta, tuesday, '10:00', r102).
teaches(F, S) :- class(S, F, _, _, _).
main :- teaches(F, aiml), writeln(aiml_faculty=F),
        forall(class(S, _, monday, T, R), writeln([S,T,R])).
