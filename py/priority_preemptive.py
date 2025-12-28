import csv

def priority_value(p):
    if p == "high": return 1
    if p == "normal": return 2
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

def priority_preemptive(processes, cs_time=0.001):
    time = 0.0
    schedule = []
    finish_times = {}
    ready = []
    remaining_burst = {p["id"]: p["burst"] for p in processes}
    procs = sorted(processes, key=lambda x: x["arrival"])
    
    last_p_id = None
    total_cs = 0
    current_p = None

    while procs or ready or current_p:
        while procs and procs[0]["arrival"] <= time:
            ready.append(procs.pop(0))
        
        ready.sort(key=lambda x: x["priority"])

        if ready:
            if current_p is None or ready[0]["priority"] < current_p["priority"]:
                if current_p:
                    ready.append(current_p)
                    ready.sort(key=lambda x: x["priority"])
                
                current_p = ready.pop(0)
                
                if last_p_id is not None and last_p_id != current_p["id"]:
                    time += cs_time
                    total_cs += 1
                last_p_id = current_p["id"]

        if current_p:
            next_event = procs[0]["arrival"] if procs else float('inf')
            work_done = min(remaining_burst[current_p["id"]], next_event - time)
            
            if work_done <= 0: work_done = remaining_burst[current_p["id"]]

            start = time
            time += work_done
            remaining_burst[current_p["id"]] -= work_done
            
            schedule.append((start, time, current_p["id"]))

            if remaining_burst[current_p["id"]] <= 0:
                finish_times[current_p["id"]] = time
                current_p = None
        else:
            if procs:
                time = float(procs[0]["arrival"])
            else:
                break

    return schedule, finish_times, total_cs

def sonuclari_olustur(algo_adi, schedule, finish_times, processes, total_cs):
    waiting_times = []
    turnaround_times = []
    for p in processes:
        ta = finish_times[p["id"]] - p["arrival"]
        wt = ta - p["burst"]
        turnaround_times.append(ta)
        waiting_times.append(wt)

    tp_points = [50, 100, 150, 200]
    throughput = {t: sum(1 for f in finish_times.values() if f <= t) for t in tp_points}
    
    total_time = schedule[-1][1]
    busy_time = sum(s[1] - s[0] for s in schedule)
    utilization = (busy_time / total_time) * 100

    output = f"ALGORITHM: {algo_adi}\n\n"
    output += "a) ZAMAN TABLOSU\n"
    for s in schedule:
        output += f"[{s[0]:.3f}]--{s[2]}--[{s[1]:.3f}]\n"

    output += f"\nb) BEKLEME SURESI\nOrtalama: {sum(waiting_times)/len(waiting_times):.3f}\nMaksimum: {max(waiting_times)}\n"
    output += f"\nc) TAMAMLANMA SURESI\nOrtalama: {sum(turnaround_times)/len(turnaround_times):.3f}\nMaksimum: {max(turnaround_times)}\n"
    output += "\nd) THROUGHPUT\n"
    for t, v in throughput.items():
        output += f"T={t} -> {v} is tamamlandi\n"
    output += f"\ne) ORTALAMA CPU VERIMLILIGI: %{utilization:.2f}\n"
    output += f"f) TOPLAM BAGLAM DEGISTIRME SAYISI: {total_cs}\n"
    
    return output

if __name__ == "__main__":
    print("PREEMPTIVE PRIORITY CASE 2 basladi")

    processes = read_processes("odev1_case2.csv")

    schedule, finish_times, total_cs = priority_preemptive(processes)

    output_text = sonuclari_olustur(
        "PREEMPTIVE PRIORITY - CASE 2",
        schedule,
        finish_times,
        processes,
        total_cs
    )

    with open("priority_preemptive_case2_output.txt", "w", encoding="utf-8") as f:
        f.write(output_text)

    print("PREEMPTIVE PRIORITY CASE 2 bitti")
