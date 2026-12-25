colour(red). colour(green). colour(blue).
% Australia map: adjacent regions must differ
solve([WA,NT,SA,Q,NSW,V,T]) :-
    colour(WA), colour(NT), WA \== NT,
    colour(SA), SA \== WA, SA \== NT,
    colour(Q), Q \== NT, Q \== SA,
    colour(NSW), NSW \== Q, NSW \== SA,
    colour(V), V \== SA, V \== NSW,
    colour(T).
main :- solve(S), !, writeln([wa,nt,sa,q,nsw,v,t]), writeln(S).
