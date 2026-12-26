# RAID Analyzer

A Python-based interactive application that simulates and compares different RAID configurations in terms of data reliability, storage performance, and I/O operations.

## Features

- Compare No RAID, RAID 1, and RAID 6.
- Handle missing sensor data using mean imputation.
- Calculate data reliability and disk failure probabilities.
- Simulate parallel disk operations using multithreading.
- Measure read time, write time, and average IOPS.
- Visualize results using interactive web-based reports and charts.

## Technologies Used

- **Python** – Core programming language.
- **Gradio** – Interactive web interface.
- **NumPy** – Numerical calculations.
- **Pandas** – Data processing and CSV handling.
- **Matplotlib** – Data visualization.
- **Threading** – Parallel disk operation simulation.

## RAID Comparison

| Feature | No RAID | RAID 1 | RAID 6 |
|---------|---------|--------|--------|
| Number of Disks | 1 | 2 | 4 |
| Write I/O Operations | 1 | 2 | 6 |
| Fault Tolerance | 0 disks | 1 disk | 2 disks |
| Redundancy | None | Mirroring | Dual Parity |
| Storage Efficiency | 100% | 50% | 50% |

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/amrKhaled-sayed/RAID-Analyzer.git
```

### 2. Navigate to the project directory

```bash
cd RAID-Analyzer
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the application

```bash
python raid_analyzer.py
```

Open the local URL displayed in your terminal.

## How It Works

1. Upload a CSV file containing sensor readings.
2. Detect and replace missing values with column averages.
3. Select a RAID configuration or compare all configurations.
4. Simulate disk read and write operations.
5. Calculate reliability and performance metrics.
6. Display the results through charts and a detailed report.

## Mathematical Model

The simulation assumes an independent disk failure probability of 5%.

### No RAID

$$R = 1 - P$$

### RAID 1

$$R = 1 - P^2$$

### RAID 6

$$R = 1 - 4P^3(1-P) - P^4$$

Where **P** represents the probability of a single disk failure.

### Theoretical Reliability

| RAID Level | Reliability |
|------------|-------------|
| No RAID | 95% |
| RAID 1 | 99.75% |
| RAID 6 | 99.951875% |

The application multiplies these probabilities by the percentage of originally recorded sensor readings to calculate the final reliability score.

## Performance Simulation

The application uses multithreading to simulate multiple disks operating simultaneously.

- Disk I/O latency: 2 milliseconds
- Logical operations per test: 200
- One thread per disk

### IOPS Calculation

$$IOPS = \frac{Total\ Operations}{Execution\ Time}$$

The final average IOPS is calculated using both read and write performance.

## Dataset

The included dataset contains temperature and humidity sensor readings.

Example:

```csv
timestamp,temperature,humidity
2026-01-01 00:00:00,26.04,69.63
2026-01-01 01:00:00,27.46,71.16
2026-01-01 02:00:00,25.99,46.48
```

Custom CSV files must contain `temperature` and `humidity` columns.

## Project Structure

```text
RAID-Analyzer/
├── raid_analyzer.py
├── sensor_readings.csv
├── requirements.txt
└── README.md
```

## Learning Objectives

- Understanding RAID architectures.
- Exploring fault tolerance and data redundancy.
- Applying multithreading and parallel computing.
- Analyzing storage system performance.
- Handling missing data.
- Visualizing and interpreting experimental results.

## Limitations

This project simulates disk operations using software-based time delays. Actual hardware performance may differ depending on disk technology, RAID controllers, caching, and operating system scheduling.

## Team Members

This project was developed collaboratively by a team of Computer Science students at Benha National University.

- Amr Emad
- Amr Khaled El-Fahl
- Amr Khaled Sayed
- Ziad Wael
- Mohamed Khaled El-Fahl
- Mohamed Hatem
- Marwan Mohamed Mohamed

## University

**Benha National University**  
Faculty of Computer Science
