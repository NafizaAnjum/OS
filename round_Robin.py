def round_robin_scheduling_from_file(filename, time_quantum):
    with open(filename, 'r') as f:
        lines = f.readlines()

    processes = []  
    for line in lines:
        line = line.strip()
        if line and not line.startswith("#"):
            pid, bt = line.split()
            bt = int(bt)
            processes.append([pid, bt, bt])  

    n = len(processes)
    waiting_time = {p[0]: 0 for p in processes}
    turnaround_time = {p[0]: 0 for p in processes}
    complete_time = {}
    ready_queue = processes.copy()
    time = 0
    gantt_chart = []

    while any(p[2] > 0 for p in ready_queue):  # While any process has remaining time
        for process in ready_queue:
            pid, bt, remaining = process
            if remaining > 0:
                exec_time = min(time_quantum, remaining)
                gantt_chart.append((pid, time, time + exec_time))
                time += exec_time
                process[2] -= exec_time
                if process[2] == 0:
                    complete_time[pid] = time

    # Step 2: Calculate turnaround and waiting time
    for pid, bt, _ in processes:
        turnaround_time[pid] = complete_time[pid]
        waiting_time[pid] = turnaround_time[pid] - bt

    # Step 3: Display
    print("\nProcess\tBurst Time\tWaiting Time\tTurnaround Time")
    for pid, bt, _ in processes:
        print(f"{pid}\t{bt}\t\t{waiting_time[pid]}\t\t{turnaround_time[pid]}")

    avg_wt = sum(waiting_time.values()) / n
    avg_tat = sum(turnaround_time.values()) / n
    print(f"\nAverage Waiting Time: {avg_wt:.2f}")
    print(f"Average Turnaround Time: {avg_tat:.2f}")

    # Gantt chart
    print("\nGantt Chart:")
    gantt_line = "| " + " | ".join(f"{pid}" for pid, _, _ in gantt_chart) + " |"
    time_line = str(gantt_chart[0][1]) + "".join(f"{' ' * 4}{end}" for _, _, end in gantt_chart)
    print(gantt_line)
    print(time_line)

# Run the Round Robin Scheduler
round_robin_scheduling_from_file("input.txt", time_quantum=3)
