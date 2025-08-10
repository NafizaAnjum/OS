def sjf_scheduling_from_file(filename):
    with open(filename, 'r') as f:
        lines = f.readlines()

    burst_times = []
    for line in lines:
        line = line.strip()
        if line and not line.startswith("#"):
            pid, bt = line.split()
            burst_times.append((pid, int(bt)))

    # Sort by burst time
    burst_times.sort(key=lambda x: x[1])

    n = len(burst_times)
    waiting_time = [0] * n
    turnaround_time = [0] * n
    start_time = 0
    gantt_chart = []
    idle_time = 0  # No idle time since all processes arrive at 0

    for i in range(n):
        pid, bt = burst_times[i]
        waiting_time[i] = start_time
        turnaround_time[i] = waiting_time[i] + bt
        gantt_chart.append((pid, start_time, start_time + bt))
        start_time += bt

    print("\nProcess\tBurst Time\tWaiting Time\tTurnaround Time")
    for i in range(n):
        pid, bt = burst_times[i]
        print(f"{pid}\t{bt}\t\t{waiting_time[i]}\t\t{turnaround_time[i]}")

    avg_wt = sum(waiting_time) / n
    avg_tat = sum(turnaround_time) / n

    print(f"\nAverage Waiting Time: {avg_wt:.2f}")
    print(f"Average Turnaround Time: {avg_tat:.2f}")
    print(f"Idle Time: {idle_time} (All processes arrive at time 0)")

    print("\nGantt Chart:")
    gantt_line = "| " + " | ".join(f"{pid}" for pid, _, _ in gantt_chart) + " |"
    time_line = "0" + "".join(f"{' ' * 4}{end}" for _, _, end in gantt_chart)
    print(gantt_line)
    print(time_line)

# Run it
sjf_scheduling_from_file("input.txt")