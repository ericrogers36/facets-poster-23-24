#!/bin/python3

import argparse
import dobble
import itertools
import timeit

def time_generator(q, cdobble=False):
    start = timeit.default_timer()
    d = dobble.DobbleDeck(q, cdobble=cdobble)
    delta_t = timeit.default_timer() - start

    return (d, delta_t)

def test_generator(q, cdobble=False, log=False):
    if log:
        print(f"q = {q}: ", end="", flush=True)

    print("timing")
    d, delta_t = time_generator(q, cdobble)

    if log:
        print(f"generated in {round(delta_t, 4)} seconds... ", end="", flush=True)

    assert(len(d) == q**2+q+1)

    cards = d.cards

    for c in cards:
        assert(len(c) == q+1)

    for c1, c2 in itertools.combinations(cards, 2):
        n_same = 0
        for n in c1:
            n_same += n in c2
        assert(n_same == 1)

    if log:
        print(f" passed checks")

    return delta_t

if __name__ == "__main__":
    primes = [2, 3, 5, 7, 11, 13, 17, 23, 29, 31]
    prime_powers = [4, 8, 9, 16, 27, 32]

    parser = argparse.ArgumentParser()
    parser.add_argument("--cdobble", action="store_true", help="use C backend rather than Python (+Sympy)")
    parser.add_argument("--primes", action="store_true", help="only test example prime qs ("+str(primes)[1:-1]+")")
    parser.add_argument("--prime-powers", action="store_true", help="only test example prime power qs ("+str(prime_powers)[1:-1]+")")
    parser.add_argument("--single-q", type=int, help="only test a single value of q")
    args = parser.parse_args()

    qs = primes+prime_powers

    if args.single_q:
        qs = [args.single_q]
    elif (args.primes or args.prime_powers) and not (args.primes and args.prime_powers):
        if args.primes:
            qs = primes
        if args.prime_powers:
            qs = prime_powers

    qs.sort()

    for q in qs:
        try:
            delta_t = test_generator(q, cdobble=args.cdobble, log=True)
        except KeyboardInterrupt:
            print("keyboard interrupt")
            exit(130)
    print("passed all generation tests")
