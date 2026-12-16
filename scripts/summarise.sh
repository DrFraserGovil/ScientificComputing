#!/bin/bash
# Count the failures for each mass, in the file given as the first argument
grep "failed" "$1" | cut -d, -f2 | sort | uniq -c
