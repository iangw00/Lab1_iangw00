# Lab 1: Grade Evaluator & Archiver 

## Overview
This project processes student grades from `grades.csv`, computes final weighted grades and GPAs, checks pass/fail criteria, and includes a Bash script (`organizer.sh`) to archive grade files and log operations.

## Features
- **Validation:** Ensures scores are between 0–100% and category weights sum to 100% (60% formative / 40% summative).
- **GPA Calculation:** Uses the formula `GPA = (Total Grade / 100) * 5.0`.
- **Pass/Fail Check:** Requires at least 50% score in both Formative and Summative sections.
- **Resubmission Logic:** Identifies highest-weighted failed formative assignments for resubmission.
- **File Archiving:** `organizer.sh` moves `grades.csv` to an `archive/` folder with a timestamp, resets `grades.csv`, and appends details to `organizer.log`.

## Execution

### 1. Run Python Grade Evaluator
```bash
python grade-evaluator.py