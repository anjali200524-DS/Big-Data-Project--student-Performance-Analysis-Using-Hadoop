#!/usr/bin/env python3
"""
Reducer.py - Student Performance Analysis
Big Data Project

Input  : TAB-separated key-value pairs from Mapper  ->  subject \t marks
Output : subject \t average_marks \t total_students \t max_marks \t min_marks
"""

import sys

current_subject  = None
marks_list       = []

for line in sys.stdin:
    line = line.strip()

    if not line:
        continue

    parts = line.split("\t")
    if len(parts) != 2:
        continue

    subject   = parts[0].strip()
    marks_str = parts[1].strip()

    try:
        marks = int(marks_str)
    except ValueError:
        continue

    # Hadoop sorts mapper output by key, so same subjects come together
    if current_subject == subject:
        marks_list.append(marks)
    else:
        # Emit result for previous subject
        if current_subject is not None:
            total    = len(marks_list)
            avg      = round(sum(marks_list) / total, 2)
            max_mark = max(marks_list)
            min_mark = min(marks_list)
            print(f"{current_subject}\tAvg: {avg}\tStudents: {total}\tMax: {max_mark}\tMin: {min_mark}")

        # Start new subject
        current_subject = subject
        marks_list      = [marks]

# Emit the last subject
if current_subject is not None:
    total    = len(marks_list)
    avg      = round(sum(marks_list) / total, 2)
    max_mark = max(marks_list)
    min_mark = min(marks_list)
    print(f"{current_subject}\tAvg: {avg}\tStudents: {total}\tMax: {max_mark}\tMin: {min_mark}")
