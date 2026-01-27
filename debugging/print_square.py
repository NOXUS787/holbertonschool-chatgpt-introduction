#!/usr/bin/python3
import sys

if len(sys.argv) != 2:
    print("Usage: print_square.py <size>")
    sys.exit(1)

size = int(sys.argv[1])

for i in range(size):
    print("#" * size)
