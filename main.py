from collections import deque


def read_int(prompt, minimum=0):
    while True:
        try:
            value = int(input(prompt))
            if value >= minimum:
                return value
        except ValueError:
            pass
        print(f'Enter an integer greater than or equal to {minimum}.')


def read_processes():
    n = read_int('Number of processes: ', 1)
    arrival, burst = [], []
    for i in range(n):
        arrival.append(read_int(f'Arrival time of P{i + 1}: '))
        burst.append(read_int(f'Burst time of P{i + 1}: ', 1))
    return arrival, burst


def show_results(arrival, burst, completion, chart):
    # Turnaround = completion - arrival; waiting = turnaround - burst.
    print('\nGantt Chart:')
    print(' | '.join(f'{start} -- {name} -- {end}' for name, start, end in chart))
    print('\nProcess  AT  BT  CT  WT  TAT')
    waiting, turnaround = [], []
    for i in range(len(arrival)):
        tat = completion[i] - arrival[i]
        wt = tat - burst[i]
        waiting.append(wt)
        turnaround.append(tat)
        print(f'P{i+1:<7} {arrival[i]:>2}  {burst[i]:>2}  {completion[i]:>2}  {wt:>2}  {tat:>3}')
    print(f'Average Waiting Time: {sum(waiting)/len(waiting):.2f}')
    print(f'Average Turnaround Time: {sum(turnaround)/len(turnaround):.2f}')


def fcfs(arrival, burst):
    # Earlier arrivals execute first; ties follow input order.
    order = sorted(range(len(arrival)), key=lambda i: (arrival[i], i))
    time, chart = 0, []
    completion = [0] * len(arrival)
    for i in order:
        if time < arrival[i]:
            chart.append(('Idle', time, arrival[i]))
            time = arrival[i]
        chart.append((f'P{i+1}', time, time + burst[i]))
        time += burst[i]
        completion[i] = time
    show_results(arrival, burst, completion, chart)


def round_robin(arrival, burst, quantum):
    # Each ready process runs for at most one time quantum.
    n = len(arrival)
    order = sorted(range(n), key=lambda i: (arrival[i], i))
    remaining = burst.copy()
    completion = [0] * n
    ready = deque()
    time, next_index = 0, 0
    chart = []
    while next_index < n or ready:
        if not ready and time < arrival[order[next_index]]:
            next_time = arrival[order[next_index]]
            chart.append(('Idle', time, next_time))
            time = next_time
        while next_index < n and arrival[order[next_index]] <= time:
            ready.append(order[next_index])
            next_index += 1
        i = ready.popleft()
        duration = min(quantum, remaining[i])
        chart.append((f'P{i+1}', time, time + duration))
        time += duration
        remaining[i] -= duration
        # New arrivals enter the queue before the interrupted process returns.
        while next_index < n and arrival[order[next_index]] <= time:
            ready.append(order[next_index])
            next_index += 1
        if remaining[i] > 0:
            ready.append(i)
        else:
            completion[i] = time
    show_results(arrival, burst, completion, chart)


def read_row(prompt, size, minimums=None):
    while True:
        try:
            row = list(map(int, input(prompt).split()))
            if len(row) == size and all(x >= 0 for x in row):
                if minimums is None or all(x >= y for x, y in zip(row, minimums)):
                    return row
        except ValueError:
            pass
        print('Enter the correct number of nonnegative integers; maximum must cover allocation.')


def bankers():
    n = read_int('Number of processes: ', 1)
    m = read_int('Number of resources: ', 1)
    print('Enter Allocation matrix (space-separated values):')
    allocation = [read_row(f'P{i}: ', m) for i in range(n)]
    print('Enter Maximum matrix (space-separated values):')
    maximum = [read_row(f'P{i}: ', m, allocation[i]) for i in range(n)]
    available = read_row('Available resources: ', m)
    # Need is the remaining number of resources required by each process.
    need = [[maximum[i][j] - allocation[i][j] for j in range(m)] for i in range(n)]
    work = available.copy()
    finished = [False] * n
    sequence = []
    print('\nNeed Matrix:')
    for i, row in enumerate(need):
        print(f'P{i}: {row}')
    # Simulate completion of processes whose remaining needs can be met.
    while len(sequence) < n:
        progress = False
        for i in range(n):
            if not finished[i] and all(need[i][j] <= work[j] for j in range(m)):
                for j in range(m):
                    work[j] += allocation[i][j]
                finished[i] = True
                sequence.append(f'P{i}')
                progress = True
        if not progress:
            break
    if len(sequence) == n:
        print('\nSystem is in a Safe State.')
        print('Safe Sequence: ' + ' → '.join(sequence))
    else:
        print('\nSystem is in an Unsafe State.')
        print('No safe sequence exists.')


def main():
    while True:
        print('\n=== CPU Scheduling and Banker\'s Algorithm ===')
        print('1. First Come First Serve (FCFS)')
        print('2. Round Robin (RR)')
        print("3. Banker's Algorithm")
        print('4. Exit')
        choice = input('Choose an option: ').strip()
        if choice == '1':
            fcfs(*read_processes())
        elif choice == '2':
            arrival, burst = read_processes()
            quantum = read_int('Time quantum: ', 1)
            round_robin(arrival, burst, quantum)
        elif choice == '3':
            bankers()
        elif choice == '4':
            print('Thank you for using my .')
            break
        else:
            print('Invalid option. Try again.')


if __name__ == '__main__':
    main()
