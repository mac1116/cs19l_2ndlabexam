CPU SCHEDULING AND BANKER'S ALGORITHM

Requirements: Python 3. No external libraries required.

How to run:
1. Extract the ZIP file.
2. Open a terminal in the extracted folder.
3. Run python main.py (or python3 main.py / py main.py).
4. Choose 1 for FCFS, 2 for Round Robin, 3 for Banker's Algorithm, or 4 to exit.

FCFS is non-preemptive: processes execute in arrival order until completion.
Round Robin is preemptive: processes take turns using a positive time quantum.
Both display execution intervals (Gantt chart), individual process metrics,
and average waiting and turnaround times. Idle CPU intervals are included.
Ties in arrival time follow input order. Arrivals at a quantum boundary join
before the interrupted process is requeued.

Banker's Algorithm computes Need = Maximum - Allocation and checks whether
all processes can finish in some order. Enter matrix rows separated by spaces.
The program displays the need matrix, safety status, and safe sequence if any.
An unsafe state indicates that deadlock is possible, not necessarily present.

Files:
main.py - commented source code
sample_input_output.txt - FCFS and Round Robin sample runs
bankers_output.txt - safe and unsafe Banker output examples (outputs only)
