#!/bin/bash

# 1. Check if archive folder exists; if not, create it
if [ ! -d "archive" ]; then
    mkdir archive
fi

# 2. Check if grades.csv exists
if [ ! -f "grades.csv" ]; then
    echo "Error: grades.csv does not exist."
    exit 1
fi

# 3. Generate current timestamp (Format: YYYYMMDD-HHMMSS)
TIMESTAMP=$(date +"%Y%m%d-%H%M%S")
ARCHIVED_FILE="grades_${TIMESTAMP}.csv"

# 4. Move and rename original file into archive folder
mv grades.csv "archive/${ARCHIVED_FILE}"

# 5. Create a new empty grades.csv for workspace reset
touch grades.csv

# 6. Append log details to organizer.log
LOG_ENTRY="$(date +"%Y-%m-%d %H:%M:%S") | Original: grades.csv | Archived: archive/${ARCHIVED_FILE}"
echo "$LOG_ENTRY" >> organizer.log

echo "Successfully archived grades.csv to archive/${ARCHIVED_FILE}"