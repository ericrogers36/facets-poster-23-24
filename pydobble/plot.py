#!/bin/python3

import csv
import matplotlib.pyplot as plt
import numpy
import sys

if __name__ == "__main__":
    alldata = []
    for file in sys.argv[1:]:
        reader = csv.reader(open(file, "r"), delimiter=",")
        filedata = {
            "name": file,
            "qs": numpy.array([]),
            "ts": numpy.array([]),
            "tmean": numpy.array([])
        }
        for i, row in enumerate(reader):
            if i > 0:
                filedata["qs"] = numpy.append(filedata["qs"], int(row[0]))
                filedata["ts"] = numpy.array([float(t) for t in row[1:]]) if filedata["ts"].size == 0 else numpy.vstack((filedata["ts"], [float(t) for t in row[1:]]))
        filedata["tmean"] = numpy.matmul(filedata["ts"], numpy.ones(filedata["ts"].shape[1])) / filedata["ts"].shape[1]
        alldata.append(filedata)

    for f in alldata:
        plt.plot(f["qs"], f["tmean"])

    plt.show()
