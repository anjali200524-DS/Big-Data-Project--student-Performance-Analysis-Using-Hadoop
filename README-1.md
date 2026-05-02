# 🎓 Student Performance Analysis using Hadoop

## Big Data Fundamentals Project
*Implemented using Hadoop Ecosystem (HDFS + MapReduce)*

---

## 📌 Project Title
**Student Performance Analysis using Hadoop MapReduce**

---

## 📋 Problem Statement
In large educational institutions, analyzing student performance across multiple subjects manually is inefficient and time-consuming. This project leverages the Hadoop MapReduce framework to process a large student dataset and compute subject-wise statistics such as average marks, highest marks, lowest marks, and total student count — enabling data-driven insights into academic performance.

---

## 📊 Dataset Description
- **File:** `dataset.csv`
- **Format:** CSV (Comma-Separated Values)
- **Fields:**
  | Column | Description |
  |--------|-------------|
  | student_id | Unique student identifier |
  | student_name | Name of the student |
  | subject | Subject name |
  | marks | Marks obtained (out of 100) |
  | grade | Grade assigned (A/B/C/D) |

- **Records:** 50 rows (10 students × 5 subjects)
- **Subjects Covered:** Mathematics, Science, English, History, Computer Science

---

## ⚙️ MapReduce Logic

### Mapper (`Mapper.py`)
- Reads each line from the CSV dataset
- Skips the header row
- Extracts `subject` and `marks` fields
- **Emits:** `subject → marks` (key-value pair)

### Reducer (`Reducer.py`)
- Receives sorted `(subject, marks)` pairs from Mapper
- Groups all marks for the same subject
- Computes: **Average Marks**, **Max Marks**, **Min Marks**, **Student Count**
- **Emits:** Final aggregated statistics per subject

---

## 🚀 Steps to Run

### Prerequisites
- Hadoop installed and configured (Cloudera / standalone)
- Python 3.x available on all nodes

### 1. Start Hadoop Services
```bash
start-all.sh
```

### 2. Upload Dataset to HDFS
```bash
hadoop fs -mkdir /student_input
hadoop fs -put dataset.csv /student_input/
```

### 3. Run MapReduce Job
```bash
hadoop jar /usr/lib/hadoop-mapreduce/hadoop-streaming.jar \
  -input /student_input/dataset.csv \
  -output /student_output \
  -mapper Mapper.py \
  -reducer Reducer.py \
  -file Mapper.py \
  -file Reducer.py
```

### 4. View Output
```bash
hadoop fs -cat /student_output/part-00000
```

### 5. Local Testing (without Hadoop)
```bash
cat dataset.csv | python3 Mapper.py | sort | python3 Reducer.py
```

---

## 📈 Sample Output
```
Computer Science    Avg: 84.3    Students: 10    Max: 95    Min: 67
English             Avg: 80.4    Students: 10    Max: 93    Min: 68
History             Avg: 75.6    Students: 10    Max: 87    Min: 58
Mathematics         Avg: 77.3    Students: 10    Max: 92    Min: 55
Science             Avg: 77.1    Students: 10    Max: 91    Min: 60
```

---

## 🛠️ Technologies Used
- **Hadoop** (HDFS, MapReduce, Hadoop Streaming)
- **Python 3** (Mapper & Reducer scripts)
- **Hive** (for SQL-based querying on HDFS data)
- **Cloudera** (Hadoop distribution platform)
- **Linux** (Ubuntu / CentOS environment)

---

## 📁 Repository Structure
```
├── Project-Report.pdf
├── Mapper.py
├── Reducer.py
├── dataset.csv
└── README.md
```
