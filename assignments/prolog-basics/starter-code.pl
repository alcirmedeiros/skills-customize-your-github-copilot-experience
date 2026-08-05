% Prolog Basics - Starter Code
% Carregue este arquivo e complete os predicados marcados com TODO.

% ===== Facts =====
animal(cat).
animal(dog).
animal(parrot).

likes(alice, pizza).
likes(alice, chess).
likes(bob, chess).
likes(bob, soccer).
likes(carol, pizza).
likes(carol, music).

has_pet(alice, luna).
has_pet(bob, rex).
has_pet(carol, kiwi).

pet_type(luna, cat).
pet_type(rex, dog).
pet_type(kiwi, parrot).

% ===== TODO Rules =====

% friend(X, Y) is true when X and Y like at least one same thing.
friend(_X, _Y) :-
    % TODO: substituir esta linha pela regra correta
    fail.

% pet_owner(Person, PetType) is true when Person has a pet of PetType.
pet_owner(_Person, _PetType) :-
    % TODO: substituir esta linha pela regra correta
    fail.

% compatible(P1, P2) is true when they have at least one common interest.
% Bônus: pense em como evitar pares invertidos duplicados em consultas de exemplo.
compatible(_P1, _P2) :-
    % TODO: substituir esta linha pela regra correta
    fail.
