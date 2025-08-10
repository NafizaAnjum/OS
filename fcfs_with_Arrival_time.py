def fcfs_a(filename):
    with open (filename,'r') as f:
        lines=f.readlines()

    p=[]

    for line in lines:
        pid, at, bt=line.split()
        p.append((pid, int(at), int(bt)))

    p.sort(key=lambda x:x[1])

    n=len(p)
    wt=[0]*n
    tat=[0]*n
    ct=[0]*n
    st=0
    idle_total = 0
    gc=[]

    for i in range(n):
        pid, at, bt = p[i]

        if st<at:
            gc.append("Idle", st, at)
            idle_total+=at-st
            st=at
        
        wt[i]=st-at
        tat[i]=wt[i]+bt
        ct[i]=st+bt
        gc.append((pid,st,st+at))
        st+=bt

    print("\nProcess\tArrival Time\tBrust Time\tWaiting Time\tTurnaround Time\tCompletion Time")
    for i in range(n):
        pid, at ,bt =p[i]
        print(f"{pid}\t{at}\t\t{bt}\t\t{wt[i]}\t\t{tat[i]}\t\t{ct[i]}")

    avg_wt = sum(wt) / n
    avg_tat = sum(tat) / n

    print(f"Average Waiting Time: {avg_wt: .2f}")
    print(f"Average Turnaround Time: {avg_tat:.2f}")
    print(f"Total CPU Idle Time: {idle_total}")

    print("\nGantt Chart:")
    gantt_line="|"+"|".join(f"{pid}" for pid,_,_ in gc)+"|"
    time_line="0"+"".join(f"{' '*2}{end}"for _,_,end in gc)

    print(gantt_line)
    print(time_line)

fcfs_a("arrive.txt")
