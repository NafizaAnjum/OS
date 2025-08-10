def fcfs(filename):
    with open(filename, 'r') as f:
        lines = f.readlines()

    p = []  
    
    for line in lines:
        pid, bt = line.split()  
        p.append((pid, int(bt)))  

    n = len(p)  
    wt = [0] * n  
    tat = [0] * n  
    st = 0  
    gc = []  

    for i in range(n):
        pid, bt = p[i]
        wt[i] = st  
        tat[i] = wt[i] + bt
        gc.append((pid, st, st + bt))  
        st += bt  

    print("\nProcess\tBurst Time\tWaiting Time\tTurnaround Time")
    for i in range(n):
        pid, bt = p[i]
        print(f"{pid}\t{bt}\t\t{wt[i]}\t\t{tat[i]}")

    avg_wt = sum(wt) / n
    avg_tat = sum(tat) / n

    print(f"\nAverage Waiting Time: {avg_wt:.2f}")
    print(f"Average Turnaround Time: {avg_tat:.2f}")

    print("\nGantt Chart:")
    gantt_line= "|"+"| ".join(f"{pid}" for pid,_,_ in gc)+"|"
    time_line = "0"+"".join(f"{' '*2}{end}"  for _,_,end in gc)
    print(gantt_line)
    print(time_line)

fcfs("input.txt")
