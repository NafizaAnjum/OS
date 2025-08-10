print("\nGantt chart")
chart="|"
time=[0]
for i in range(1,len(process_sequence)):
    if process_sequence[i-1]!=process_sequence[i]:
        chart+=f"{process_sequence[i-1]}"
        times.append(i)
    chart+=f"{process_sequence[-1]}"
    times.append(len(process_sequence))

    print(chart)
    print("".join(f"{str(t):>5}" for t in times))
