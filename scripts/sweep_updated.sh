#!/bin/bash
# Run the simulation for each mass, with Python doing the repeats
set -e
repeats=$1

echo "run,mass,result" > big_results.csv
batch=1
for mass in 1.0 1.5 2.0 2.5
do
    ./simulate_updated.py "$mass" "$repeats" "$batch" >> big_results.csv
    batch=$((batch + 1))
done
