def priority_np_a(filename):
    with open(filename, 'r') as f:
        lines = f.readlines()

    p = []  
    for line in lines:
        line = line.strip()
        if line and not line.startswith("#"):
            pid, at, bt, pr = line.split()
            p.append((pid, int(at), int(bt), int(pr)))

    n=len(p)
    completed=0
    is_completed=[False]*n

    st=0
    wt=[0]*n
    tat=[0]*n
    ct=[0]*n
    idle_t=0
    gc=[]

    while completed != n:
        idx = -1
        highest_priority = float('inf')
        for i in range(n):
            pid, at, bt, pr = p[i]
            if at<=st and not is_completed[i]:
                if pr<highest_priority or (pr==highest_priority and at<p[idx][1]):
                    highest_priority=pr
                    idx=i


        if idx == -1:
            gc.append(("Idle", st, st + 1))
            st += 1
            idle_t += 1
        else:
            pid, at, bt, pr = p[idx]
            wt[idx] = st - at
            tat[idx] = bt + wt[idx]
            ct[idx] = st+bt
            gc.append((pid, st, st+bt))
            is_completed[idx] = True
            completed += 1
            st+=bt

    print("\nProcess\tArrival\tBurst\tPriority\tWaiting\tTurnaround\tCompletion")
    for i in range(n):
        pid, at, bt, pr = p[i]
        print(f"{pid}\t{at}\t{bt}\t{pr}\t\t{wt[i]}\t{tat[i]}\t\t{ct[i]}")

    avg_wt = sum(wt) / n
    avg_tat = sum(tat) / n
    print(f"\nAverage Waiting Time: {avg_wt:.2f}")
    print(f"Average Turnaround Time: {avg_tat:.2f}")
    print(f"Total Idle Time: {idle_t}")

    print("\nGantt Chart:")
    gantt_line = "| " + " | ".join(f"{pid}" for pid, _, _ in gc) + " |"
    time_line = str(gc[0][1])
    for _, _, end in gc:
        time_line += f"{' ' * 4}{end}"
    print(gantt_line)
    print(time_line)

priority_np_a("input_priority.txt")
