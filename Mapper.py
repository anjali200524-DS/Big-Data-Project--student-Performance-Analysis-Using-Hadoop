#!/usr/bin/env python3
"""
Mapper.py - Student Performance Analysis
Big Data Project

Input  : CSV rows from dataset (student_id, student_name, subject, marks, grade)
Output : TAB-separated key-value pairs  ->  subject \t marks
"""

import sys

for line in sys.stdin:
    line = line.strip()

    # Skip header line
    if line.startswith("student_id"):
        continue

    # Skip empty lines
    if not line:
        continue

    fields = line.split(",")

    # Validate: we need exactly 5 fields
    if len(fields) != 5:
        continue

    student_id   = fields[0].strip()
    student_name = fields[1].strip()
    subject      = fields[2].strip()
    marks_str    = fields[3].strip()
    grade        = fields[4].strip()

    # Filter out rows with invalid marks
    try:
        marks = int(marks_str)
    except ValueError:
        continue

    # Emit: key = subject, value = marks
    print(f"{subject}\t{marks}")
