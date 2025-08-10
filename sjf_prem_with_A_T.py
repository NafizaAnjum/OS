def preemptive_sjf_with_arrival(filename):
    with open(filename, 'r') as f:
        lines = f.readlines()

    processes = []
    for line in lines:
        line = line.strip()
        if line and not line.startswith("#"):
            pid, at, bt = line.split()
            processes.append((pid, int(at), int(bt)))

    n = len(processes)
    remaining_time = [bt for _, _, bt in processes]
    complete = 0
    time = 0
    process_sequence = []
    idle_time = 0

    wt = [0] * n
    tat = [0] * n
    ct = [0] * n

    while complete != n:
        idx = -1
        min_rt = float('inf')

        for i in range(n):
            pid, at, bt = processes[i]
            if at <= time and remaining_time[i] > 0 and remaining_time[i] < min_rt:
                min_rt = remaining_time[i]
                idx = i

        if idx == -1:
            # CPU idle
            process_sequence.append("Idle")
            idle_time += 1
            time += 1
            continue

        pid, at, bt = processes[idx]
        process_sequence.append(pid)
        remaining_time[idx] -= 1

        if remaining_time[idx] == 0:
            complete += 1
            ct[idx] = time+1
            tat[idx] = ct[idx] - at  # Turnaround time
            wt[idx] = tat[idx] - bt  # Waiting time

        time += 1

    # Print process table
    print("\nProcess\tArrival\tBurst\tWaiting\tTurnaround\tCompletion")
    for i in range(n):
        pid, at, bt = processes[i]
        print(f"{pid}\t{at}\t{bt}\t{wt[i]}\t{tat[i]}\t\t{ct[i]}")

    avg_wt = sum(wt) / n
    avg_tat = sum(tat) / n
    print(f"\nAverage Waiting Time: {avg_wt:.2f}")
    print(f"Average Turnaround Time: {avg_tat:.2f}")
    print(f"Total CPU Idle Time: {idle_time}")

    # Gantt chart
    print("\nGantt Chart:")
    chart = "   |"
    times = [0]
    for t in range(1, len(process_sequence)):
        if process_sequence[t] != process_sequence[t - 1]:
            chart += f" {process_sequence[t - 1]} |"
            times.append(t)
    chart += f" {process_sequence[-1]} |"
    times.append(len(process_sequence))

    print(chart)
    print("".join(f"{str(t):>5}" for t in times))


# Run it
preemptive_sjf_with_arrival("arrive.txt")
