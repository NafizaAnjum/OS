def rr_a(filename,tq):
    with open (filename,'r') as f:
        lines=f.readlines()
    p=[]
    for line in lines:
        pid,at,bt = line.split()
        p.append([pid,int(at),int(bt),int(bt)])
    p.sort(key=lambda x:x[1])
    n=len(p)
    complete={}
    ready_q=[]
    gc=[]
    wt={}
    tat={}
    time=0
    i=0

    while True:
        while i<n and p[i][1]<=time:
            ready_q.append(p[i])
            i+=1
        
        if ready_q:
            current = ready_q.pop(0)
            pid,at,bt,rem=current
            ex_t=min(tq,rem)
            gc.append((pid,time,time+ex_t))
            current[3]-=ex_t
            time+=ex_t

            while i<n and p[i][1]<=time:
                ready_q.append(p[i])
                i+=1

            if current[3]>0:
                ready_q.append(current)
            else:
                complete[pid]=time 
        else:
            if i<n:
                gc.append(("Idle",time,p[i][1]))
                time=p[i][1]
            else:
                break
    for pid,at,bt,_ in p:
        tat[pid]=complete[pid]-at
        wt[pid]=tat[pid]-bt
    
    print("\nProcess\tArrival\tBurst\tWaiting\tTurnaround")
    for pid, at, bt, _ in p:
        print(f"{pid}\t{at}\t{bt}\t{wt[pid]}\t{tat[pid]}")

    avg_wt = sum(wt.values()) / n
    avg_tat = sum(tat.values()) / n
    print(f"\nAverage Waiting Time: {avg_wt:.2f}")
    print(f"Average Turnaround Time: {avg_tat:.2f}")

    print("\nGantt Chart:")
    chart = "| " + " | ".join(f"{pid}" for pid, _, _ in gc) + " |"
    timeline = str(gc[0][1]) + "".join(f"{' ' * 4}{end}" for _, _, end in gc)
    print(chart)
    print(timeline)

# Run with time quantum = 3
rr_a("arrive.txt", tq=3)
