def priority_scheduling_from_file(filename):
    # Step 1: Read data from the input file
    with open(filename, 'r') as f:
        lines = f.readlines()

    processes = []  # List to store (ProcessID, BurstTime, Priority)

    # Step 2: Extract process info from each line
    for line in lines:
        line = line.strip()
        if line and not line.startswith("#"):  # Skip comments and empty lines
            pid, bt, priority = line.split()
            processes.append((pid, int(bt), int(priority)))

    # Step 3: Sort by Priority (lower number = higher priority)
    processes.sort(key=lambda x: x[2])

    n = len(processes)
    waiting_time = [0] * n
    turnaround_time = [0] * n
    start_time = 0
    gantt_chart = []

    # Step 4: Calculate waiting time and turnaround time
    for i in range(n):
        pid, bt, pr = processes[i]
        waiting_time[i] = start_time
        turnaround_time[i] = waiting_time[i] + bt
        gantt_chart.append((pid, start_time, start_time + bt))
        start_time += bt

    # Step 5: Display Process Info
    print("\nProcess\tBurst Time\tPriority\tWaiting Time\tTurnaround Time")
    for i in range(n):
        pid, bt, pr = processes[i]
        print(f"{pid}\t{bt}\t\t{pr}\t\t{waiting_time[i]}\t\t{turnaround_time[i]}")

    # Step 6: Averages
    avg_wt = sum(waiting_time) / n
    avg_tat = sum(turnaround_time) / n
    print(f"\nAverage Waiting Time: {avg_wt:.2f}")
    print(f"Average Turnaround Time: {avg_tat:.2f}")

    # Step 7: Gantt Chart
    print("\nGantt Chart:")
    gantt_line = "| " + " | ".join(f"{pid}" for pid, _, _ in gantt_chart) + " |"
    time_line = "0" + "".join(f"{' ' * 4}{end}" for _, _, end in gantt_chart)
    print(gantt_line)
    print(time_line)

# Run it
priority_scheduling_from_file("input_priority.txt")
