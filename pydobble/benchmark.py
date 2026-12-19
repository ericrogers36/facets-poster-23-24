#!/bin/python3

import argparse
import test
import dobble
import numpy

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("qs")
    parser.add_argument("--cdobble", action="store_true", help="use C backend rather than Python (+Sympy)")
    parser.add_argument("--csv", type=str, help="export ressults to a specified .csv file")
    parser.add_argument("--nruns", type=int, help="number of times to run generation process")
    parser.add_argument("--silent", type=int, help="don't print to stdout")
    parser.add_argument("--skiptest", action="store_true", help="don't bother verifying after generation. trust me mate it should be fine")
    args = parser.parse_args()

    strqs = args.qs.replace(" ","").split(",")
    qs = []
    for q in strqs:
        if q.isdecimal():
            qs.append(int(q))
        else:
            sides = q.split("p")
            bounds = [2, 2]
            exp = 1
            if len(sides) == 2:
                if sides[1] != "":
                    if sides[1][0] == "^":
                        strexp = ""
                        for i in range(1, len(sides[1])):
                            if sides[1][i].isdecimal():
                                strexp += sides[1][i]
                            elif sides[1][i] not in ["<", ">"]:
                                raise SyntaxError("expected inequality symbol in `"+q+"'")
                            else:
                                break
                        exp = int(strexp)
                        sides[1] = sides[1][1+len(strexp):]
                        print(sides[1])
                    if sides[1][0] == "<":
                        if sides[1][1] == "=":
                            bounds[1] = int(sides[1][2:]) + 1
                        else:
                            bounds[1] = int(sides[1][1:])
                    elif sides[1][0] == ">":
                        if sides[1][1] == "=":
                            bounds[0] = int(sides[1][2:]) - 1
                        else:
                            bounds[0] = int(sides[1][1:])
                if sides[0] != "":
                    if sides[0][-1] == "=":
                        if sides[0][-2] == "<":
                            bounds[0] = int(sides[0][:-2]) - 1
                        elif sides[0][-2] == ">":
                            bounds[1] = int(sides[0][:-2]) + 1
                        else:
                            raise SyntaxError("expected `>' or `<' before `=' in `"+q+"'")
                    elif sides[0][-1] == "<":
                        bounds[0] = int(sides[0][:-1])
                    elif sides[0][-1] == ">":
                        bounds[1] = int(sides[0][:-1])
                    else:
                        raise SyntaxError("expected inequality symbol before `p' in `"+q+"'")
            else:
                raise SyntaxError("incorrect number of `p's in `"+q+"'!")
            sieve = numpy.array(dobble.sieve_of_eratosthenes(bounds[1] - 1))**exp
            inbounds = (sieve > bounds[0]) * (sieve < bounds[1])
            qs.extend(numpy.extract(inbounds, sieve).tolist())

    qs = list(set(qs))
    qs.sort()

    csvfile = None
    nruns = args.nruns if args.nruns else 1
    outputfuncs = [print] if not args.silent else []
    outputln = lambda s: [f(s) for f in outputfuncs]
    if args.csv:
        csvfilename = args.csv
        csvfile = open(csvfilename, "w+")
        outputfuncs.append(lambda ln: csvfile.write(ln+"\n"))
    outputln("q, t"+", t".join(str(i+1) for i in range(nruns)))

    for q in qs:
        dts = [0] * nruns
        for i in range(nruns):
            dts[i] = test.time_generator(q, cdobble=args.cdobble)[1] if args.skiptest else test.test_generator(q, cdobble=args.cdobble)
        outputln(str(q)+", "+", ".join("{:f}".format(dt) for dt in dts))

    if csvfile:
        csvfile.close()
