# CPU Scheduling and Banker's Algorithm

## Project Overview

This project is a Python-based console application developed for the CS19L Operating Systems laboratory examination. It demonstrates preemptive and non-preemptive CPU scheduling algorithms and implements Banker's Algorithm for deadlock avoidance.

## Implemented Algorithms

### 1. First Come First Serve (FCFS)

A non-preemptive CPU scheduling algorithm that executes processes according to their arrival time.

**Features:**
- User-defined arrival and burst times
- Gantt Chart
- Average Waiting Time
- Average Turnaround Time

### 2. Round Robin (RR)

A preemptive CPU scheduling algorithm that assigns each process a fixed time quantum to ensure fair CPU allocation.

**Features:**
- User-defined arrival and burst times
- Customizable time quantum
- Gantt Chart
- Average Waiting Time
- Average Turnaround Time

### 3. Banker's Algorithm

A deadlock avoidance algorithm that determines whether a system is in a safe or unsafe state based on resource allocation and availability.

**Features:**
- User-defined number of processes and resources
- Allocation Matrix
- Maximum Matrix
- Available Resources
- Need Matrix calculation
- Safe and unsafe state detection
- Safe sequence generation

## Technologies Used

- Python 3
- Visual Studio Code
- Git and GitHub

## Requirements

- Python 3 installed on your computer
- No external libraries required

## How to Run

1. Clone or download this repository.
2. Open the project folder in Visual Studio Code.
3. Open the terminal.
4. Execute `python main.py`.
5. Select your desired algorithm from the main menu.
6. Enter the required input values and view the results.

## Program Menu

| Option | Algorithm |
|---|---|
| 1 | First Come First Serve (FCFS) |
| 2 | Round Robin (RR) |
| 3 | Banker's Algorithm |
| 4 | Exit |

## Project Structure

| File | Description |
|---|---|
| `main.py` | Main Python source code |
| `fcfsresults.txt` | FCFS sample input and output |
| `roundrobinresults.txt` | Round Robin sample input and output |
| `bankersalgoresults.txt` | Banker's Algorithm sample output |
| `allresults.txt` | Combined program execution results |
| `README.md` | Project documentation |

## Learning Objectives

- Understand preemptive and non-preemptive CPU scheduling.
- Simulate process execution using different scheduling algorithms.
- Calculate waiting time and turnaround time.
- Understand resource allocation and deadlock avoidance.
- Implement Banker's Algorithm using Python.

## Developer

**Mheil Andrei Cenita**

- Bachelor of Science in Computer Science
- University of Mindanao
- GitHub: [mac1116](https://github.com/mac1116)

## Disclaimer

This project was developed for academic and educational purposes as part of the CS19L Operating Systems laboratory examination.
