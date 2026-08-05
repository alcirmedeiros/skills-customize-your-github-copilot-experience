% Prolog Rules and Backtracking - Starter Code
% Objetivo: praticar regras encadeadas, recursão e backtracking.

% ===== Family facts =====
parent(alice, bob).
parent(alice, carol).
parent(bob, diana).
parent(carol, eric).
parent(diana, fern).

% ===== TODO rules =====

% ancestor(X, Y) is true when X is an ancestor of Y.
% TODO: implemente caso base e caso recursivo.
ancestor(_X, _Y) :-
    fail.

% sibling(X, Y) is true when X and Y share a parent.
% TODO: complete and avoid X = Y.
sibling(_X, _Y) :-
    fail.

% has_common_ancestor(X, Y) is true when X and Y have at least one common ancestor.
% TODO: use ancestor/2 to implement.
has_common_ancestor(_X, _Y) :-
    fail.

% ===== Suggested queries (run in Prolog console) =====
% ?- ancestor(alice, diana).
% ?- ancestor(alice, Who).
% ?- sibling(bob, carol).
% ?- has_common_ancestor(diana, eric).
