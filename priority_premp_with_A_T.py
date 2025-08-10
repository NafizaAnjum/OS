def priority_preemptive_with_arrival(filename):
    with open(filename, 'r') as f:
        lines = f.readlines()

    # Read processes: (PID, ArrivalTime, BurstTime, Priority)
    processes = []
    for line in lines:
        line = line.strip()
        if line and not line.startswith("#"):
            pid, at, bt, pr = line.split()
            processes.append([pid, int(at), int(bt), int(pr)])

    n = len(processes)
    remaining_bt = [bt for _, _, bt, _ in processes]
    complete = 0
    time = 0
    idle_time = 0
    process_sequence = []

    wt = [0] * n
    tat = [0] * n
    ct = [0] * n

    while complete != n:
        idx = -1
        highest_priority = float('inf')

        # Find process with highest priority (lowest pr value) available at this time
        for i in range(n):
            pid, at, bt, pr = processes[i]
            if at <= time and remaining_bt[i] > 0:
                if pr < highest_priority or (pr == highest_priority and at < processes[idx][1]):
                    highest_priority = pr
                    idx = i

        if idx == -1:
            process_sequence.append("Idle")
            time += 1
            idle_time += 1
            continue
        
        pid, at, bt, pr=processes[idx]
        process_sequence.append(pid)
        remaining_bt[idx] -= 1

        if remaining_bt[idx] == 0:
            complete += 1
            ct[idx] = time + 1
            tat[idx] = ct[idx] - at
            wt[idx] = tat[idx] - bt

        time += 1

    # Output table
    print("\nProcess\tArrival\tBurst\tPriority\tWaiting\tTurnaround\tCompletion")
    for i in range(n):
        pid, at, bt, pr = processes[i]
        print(f"{pid}\t{at}\t{bt}\t{pr}\t\t{wt[i]}\t{tat[i]}\t\t{ct[i]}")

    avg_wt = sum(wt) / n
    avg_tat = sum(tat) / n
    print(f"\nAverage Waiting Time: {avg_wt:.2f}")
    print(f"Average Turnaround Time: {avg_tat:.2f}")
    print(f"Total Idle Time: {idle_time}")

    # Gantt Chart
    print("\nGantt Chart:")
    chart = "|"
    times = [0]
    for i in range(1, len(process_sequence)):
        if process_sequence[i] != process_sequence[i - 1]:
            chart += f" {process_sequence[i - 1]} |"
            times.append(i)
    chart += f" {process_sequence[-1]} |"
    times.append(len(process_sequence))

    print(chart)
    print("".join(f"{str(t):>5}" for t in times))


# Run the function
priority_preemptive_with_arrival("priority_preemptive.txt")
