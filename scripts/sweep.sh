#!/bin/bash
# Run the simulation several times for each mass, and record the results
repeats=$1

echo "run,mass,result" > results.csv
run=0
for i in $(seq "$repeats")
do
    for mass in 1.0 1.5 2.0 2.5
    do
        run=$((run + 1))
        result=$(./simulate.py "$mass")
        echo "$run,$mass,$result" >> results.csv
    done
done
