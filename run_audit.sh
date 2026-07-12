#!/bin/bash

echo "Almost done"

# Current date
date
# Show current directory
pwd

# Show current user
whoami

# Show current hostname
host

#Create a reports directory
mkdir -p reports

# List files in the current directory
ls
# Clear the terminal- Optional
clear 
python3 scripts/check_usage.py > reports/disk_report.txt

echo "Audit complete."
echo "Report saved to reports/disk_report.txt"
echo "Finished."
