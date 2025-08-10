def sjf_with_arrival_time(filename):
    with open(filename, 'r') as f:
        lines = f.readlines()

    processes = []
    for line in lines:
        line = line.strip()
        if line and not line.startswith("#"):
            pid, at, bt = line.split()
            processes.append((pid, int(at), int(bt)))

    n = len(processes)
    completed = 0
    start_time = 0
    idle_time = 0
    is_completed = [False] * n
    gantt_chart = []
    waiting_time = [0] * n
    turnaround_time = [0] * n
    completion_time = [0] * n

    while completed < n:
        # Find the next process with shortest burst time among those that have arrived
        idx = -1
        min_bt = float('inf')
        for i in range(n):
            pid, at, bt = processes[i]
            if at <= start_time and not is_completed[i]:
                if bt < min_bt:
                    min_bt = bt
                    idx = i
                elif bt == min_bt and at < processes[idx][1]:  # tie breaker by arrival time
                    idx = i

        if idx == -1:
            # CPU is idle
            gantt_chart.append(("Idle", start_time, start_time + 1))
            idle_time += 1
            start_time += 1
        else:
            pid, at, bt = processes[idx]
            gantt_chart.append((pid, start_time, start_time+bt))
            waiting_time[idx] = start_time - at
            turnaround_time[idx] = waiting_time[idx]+bt
            completion_time[idx] = start_time+bt
            is_completed[idx] = True
            completed += 1
            start_time+=bt

    print("\nProcess\tArrival\tBurst\tWaiting\tTurnaround\tCompletion")
    for i in range(n):
        pid, at, bt = processes[i]
        print(f"{pid}\t{at}\t{bt}\t{waiting_time[i]}\t{turnaround_time[i]}\t\t{completion_time[i]}")

    avg_wt = sum(waiting_time) / n
    avg_tat = sum(turnaround_time) / n

    print(f"\nAverage Waiting Time: {avg_wt:.2f}")
    print(f"Average Turnaround Time: {avg_tat:.2f}")
    print(f"Total CPU Idle Time: {idle_time}")

    print("\nGantt Chart:")
    gantt_line = "| " + " | ".join(f"{pid}" for pid, _, _ in gantt_chart) + " |"
    time_line = str(gantt_chart[0][1])
    for _, _, end in gantt_chart:
        time_line += f"{' ' * 4}{end}"
    print(gantt_line)
    print(time_line)


# Run the function with your file
sjf_with_arrival_time("arrive.txt")
