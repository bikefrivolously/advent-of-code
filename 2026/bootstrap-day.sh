#!/bin/bash

set -e
cd -- "$(dirname -- "$0")"

YEAR=2026
DAY=$(printf "%02d" $1)
DAY_FOLDER="day-$DAY"

if [ -d "$DAY_FOLDER" ]; then
    echo "Folder $DAY_FOLDER already exists."
    exit 1
fi

# create a new branch for the day's puzzles
git fetch
git switch -c $YEAR-$DAY_FOLDER origin/main

mkdir -p $DAY_FOLDER
cp template/{main.py,test_main.py} "$DAY_FOLDER/"
touch "$DAY_FOLDER/input.txt" "$DAY_FOLDER/test_input.txt"

git add main.py test_main.py test_input.txt
git commit -m "bootstrap $YEAR/$DAY_FOLDER"

echo "Bootstrapped $DAY_FOLDER"
