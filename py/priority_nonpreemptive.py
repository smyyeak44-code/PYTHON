import csv

def priority_value(p):
    if p == "high":
        return 1
    if p == "normal":
        return 2
    return 3


def read_processes(file_path):
    processes = []
    with open(file_path, newline='', encoding='utf-8') as csvfile:
        reader = csv.DictReader(csvfile)
        for row in reader:
            processes.append({
                "id": row["Process_ID"],
                "arrival": int(row["Arrival_Time"]),
                "burst": int(row["CPU_Burst_Time"]),
                "priority": priority_value(row["Priority"])
            })
    return processes


def priority_nonpreemptive(processes):
    ...
    time = 0
    schedule = []
    finish_times = {}
    ready = []
    processes = processes.copy()

    while processes or ready:
        for p in processes[:]:
            if p["arrival"] <= time:
                ready.append(p)
                processes.remove(p)

        if ready:
            ready.sort(key=lambda x: x["priority"])
            p = ready.pop(0)

            start = time
            end = start + p["burst"]
            schedule.append((start, end, p["id"]))
            finish_times[p["id"]] = end
            time = end
        else:
            time += 1

    return schedule, finish_times


def calculate_times(processes, finish_times):
    waiting = []
    turnaround = []

    for p in processes:
        ta = finish_times[p["id"]] - p["arrival"]
        wt = ta - p["burst"]
        turnaround.append(ta)
        waiting.append(wt)

    return waiting, turnaround


def calculate_throughput(finish_times, time_points):
    return {t: sum(1 for f in finish_times.values() if f <= t) for t in time_points}


def calculate_cpu_utilization(schedule):
    busy = sum(s[1] - s[0] for s in schedule)
    total = schedule[-1][1]
    return (busy / total) * 100


def calculate_context_switch(schedule):
    switches = 0
    prev = None
    for s in schedule:
        if prev and prev != s[2]:
            switches += 1
        prev = s[2]
    return switches


if __name__ == "__main__":
    processes = read_processes("odev1_case1.csv")

    schedule, finish_times = priority_nonpreemptive(processes.copy())
    waiting, turnaround = calculate_times(processes, finish_times)
    throughput = calculate_throughput(finish_times, [50, 100, 150, 200])
    cpu_util = calculate_cpu_utilization(schedule)
    context_switch = calculate_context_switch(schedule)

    output = ""
    output += "ALGORITHM: NON-PREEMPTIVE PRIORITY SCHEDULING\n\n"

    output += "ZAMAN TABLOSU\n"
    for s in schedule:
        output += f"[{s[0]}] -- {s[2]} -- [{s[1]}]\n"

    output += "\nBEKLEME SÜRELERİ\n"
    output += f"Ortalama: {sum(waiting)/len(waiting)}\n"
    output += f"Maksimum: {max(waiting)}\n"

    output += "\nTURNAROUND SÜRELERİ\n"
    output += f"Ortalama: {sum(turnaround)/len(turnaround)}\n"
    output += f"Maksimum: {max(turnaround)}\n"

    output += "\nTHROUGHPUT\n"
    for t, v in throughput.items():
        output += f"T={t} -> {v} process tamamlandı\n"

    output += "\nCPU UTILIZATION\n"
    output += f"%{cpu_util:.2f}\n"

    output += "\nCONTEXT SWITCH SAYISI\n"
    output += f"{context_switch}\n"

    print(output)

    with open("priority_nonpreemptive_output.txt", "w", encoding="utf-8") as f:
        f.write(output)

if __name__ == "__main__":
    print("NON-PREEMPTIVE PRIORITY CASE 2 basladi")

    processes = read_processes("odev1_case2.csv")

    schedule, finish_times = priority_nonpreemptive(processes)

    # Bekleme ve turnaround süreleri
    waiting_times = []
    turnaround_times = []
    for p in processes:
        ta = finish_times[p["id"]] - p["arrival"]
        wt = ta - p["burst"]
        turnaround_times.append(ta)
        waiting_times.append(wt)

    # Throughput
    time_points = [50, 100, 150, 200]
    throughput = {t: sum(1 for f in finish_times.values() if f <= t) for t in time_points}

    # CPU utilization
    total_time = schedule[-1][1]
    busy_time = sum(s[1] - s[0] for s in schedule)
    cpu_util = (busy_time / total_time) * 100

    # Context switch
    context_switch = 0
    prev = None
    for s in schedule:
        if prev and prev != s[2]:
            context_switch += 1
        prev = s[2]

    output = ""
    output += "ALGORITHM: NON-PREEMPTIVE PRIORITY - CASE 2\n\n"

    output += "ZAMAN TABLOSU\n"
    for s in schedule:
        output += f"[{s[0]}] -- {s[2]} -- [{s[1]}]\n"

    output += "\nBEKLEME SURELERI\n"
    output += f"Ortalama: {sum(waiting_times)/len(waiting_times):.3f}\n"
    output += f"Maksimum: {max(waiting_times)}\n"

    output += "\nTURNAROUND SURELERI\n"
    output += f"Ortalama: {sum(turnaround_times)/len(turnaround_times):.3f}\n"
    output += f"Maksimum: {max(turnaround_times)}\n"

    output += "\nTHROUGHPUT\n"
    for t, v in throughput.items():
        output += f"T={t} -> {v} process tamamlandi\n"

    output += f"\nCPU UTILIZATION: %{cpu_util:.2f}\n"
    output += f"CONTEXT SWITCH SAYISI: {context_switch}\n"

    with open("priority_nonpreemptive_case2_output.txt", "w", encoding="utf-8") as f:
        f.write(output)

    print("NON-PREEMPTIVE PRIORITY CASE 2 bitti")
