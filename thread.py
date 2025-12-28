import csv
import threading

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

def fcfs(processes, cs_time=0.001):
    time = 0.0
    schedule = []
    finish_times = {}
    procs = sorted(processes, key=lambda x: x["arrival"])
    last_p_id = None
    total_cs = 0
    for p in procs:
        if time < p["arrival"]: time = float(p["arrival"])
        if last_p_id is not None and last_p_id != p["id"]:
            time += cs_time
            total_cs += 1
        start = time
        time += p["burst"]
        schedule.append((start, time, p["id"]))
        finish_times[p["id"]] = time
        last_p_id = p["id"]
    return schedule, finish_times, total_cs

def sjf_nonpreemptive(processes, cs_time=0.001):
    time = 0.0
    schedule = []
    finish_times = {}
    ready = []
    procs = sorted(processes, key=lambda x: x["arrival"])
    last_p_id = None
    total_cs = 0
    while procs or ready:
        for p in procs[:]:
            if p["arrival"] <= time:
                ready.append(p)
                procs.remove(p)
        if ready:
            ready.sort(key=lambda x: x["burst"])
            p = ready.pop(0)
            if last_p_id is not None and last_p_id != p["id"]:
                time += cs_time
                total_cs += 1
            start = time
            time += p["burst"]
            schedule.append((start, time, p["id"]))
            finish_times[p["id"]] = time
            last_p_id = p["id"]
        else:
            time += 1
    return schedule, finish_times, total_cs

def sjf_preemptive(processes, cs_time=0.001):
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
        if ready:
            ready.sort(key=lambda x: remaining_burst[x["id"]])
            if current_p is None or remaining_burst[ready[0]["id"]] < remaining_burst[current_p["id"]]:
                if current_p: ready.append(current_p)
                current_p = ready.pop(0)
                if last_p_id is not None and last_p_id != current_p["id"]:
                    time += cs_time
                    total_cs += 1
                last_p_id = current_p["id"]
        if current_p:
            run = 0.1
            start = time
            time += run
            remaining_burst[current_p["id"]] -= run
            schedule.append((start, time, current_p["id"]))
            if remaining_burst[current_p["id"]] <= 0:
                finish_times[current_p["id"]] = time
                current_p = None
        else:
            time += 1
    return schedule, finish_times, total_cs

def round_robin(processes, quantum=2, cs_time=0.001):
    time = 0.0
    schedule = []
    finish_times = {}
    ready = []
    remaining_burst = {p["id"]: p["burst"] for p in processes}
    procs = sorted(processes, key=lambda x: x["arrival"])
    last_p_id = None
    total_cs = 0
    while procs or ready:
        while procs and procs[0]["arrival"] <= time:
            ready.append(procs.pop(0))
        if ready:
            p = ready.pop(0)
            if last_p_id is not None and last_p_id != p["id"]:
                time += cs_time
                total_cs += 1
            run = min(remaining_burst[p["id"]], quantum)
            start = time
            time += run
            remaining_burst[p["id"]] -= run
            schedule.append((start, time, p["id"]))
            last_p_id = p["id"]
            while procs and procs[0]["arrival"] <= time:
                ready.append(procs.pop(0))
            if remaining_burst[p["id"]] > 0: ready.append(p)
            else: finish_times[p["id"]] = time
        else:
            time += 1
    return schedule, finish_times, total_cs

def priority_nonpreemptive(processes, cs_time=0.001):
    time = 0.0
    schedule = []
    finish_times = {}
    ready = []
    procs = sorted(processes, key=lambda x: x["arrival"])
    last_p_id = None
    total_cs = 0
    while procs or ready:
        while procs and procs[0]["arrival"] <= time:
            ready.append(procs.pop(0))
        if ready:
            ready.sort(key=lambda x: x["priority"])
            p = ready.pop(0)
            if last_p_id is not None and last_p_id != p["id"]:
                time += cs_time
                total_cs += 1
            start = time
            time += p["burst"]
            schedule.append((start, time, p["id"]))
            finish_times[p["id"]] = time
            last_p_id = p["id"]
        else:
            time += 1
    return schedule, finish_times, total_cs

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
        if ready:
            ready.sort(key=lambda x: x["priority"])
            if current_p is None or ready[0]["priority"] < current_p["priority"]:
                if current_p: ready.append(current_p)
                current_p = ready.pop(0)
                if last_p_id is not None and last_p_id != current_p["id"]:
                    time += cs_time
                    total_cs += 1
                last_p_id = current_p["id"]
        if current_p:
            run = 0.1
            start = time
            time += run
            remaining_burst[current_p["id"]] -= run
            schedule.append((start, time, current_p["id"]))
            if remaining_burst[current_p["id"]] <= 0:
                finish_times[current_p["id"]] = time
                current_p = None
        else:
            time += 1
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

def run_and_save(algo_func, algo_name, file_name, processes, **kwargs):
    sch, fin, cs = algo_func(processes.copy(), **kwargs)
    sonuc = sonuclari_olustur(algo_name, sch, fin, processes, cs)
    with open(file_name, "w", encoding="utf-8") as f:
        f.write(sonuc)
    print(f"{algo_name} tamamlandi.")

if __name__ == "__main__":
    procs = read_processes("odev1_case1.csv")
    threads = []
    
    t1 = threading.Thread(target=run_and_save, args=(fcfs, "FCFS", "fcfs_output.txt", procs))
    t2 = threading.Thread(target=run_and_save, args=(sjf_nonpreemptive, "NON-PREEMPTIVE SJF", "sjf_nonpreemptive_output.txt", procs))
    t3 = threading.Thread(target=run_and_save, args=(sjf_preemptive, "PREEMPTIVE SJF", "sjf_preemptive_output.txt", procs))
    t4 = threading.Thread(target=run_and_save, args=(round_robin, "ROUND ROBIN", "round_robin_output.txt", procs), kwargs={'quantum': 2})
    t5 = threading.Thread(target=run_and_save, args=(priority_nonpreemptive, "NON-PREEMPTIVE PRIORITY", "priority_nonpreemptive_output.txt", procs))
    t6 = threading.Thread(target=run_and_save, args=(priority_preemptive, "PREEMPTIVE PRIORITY", "priority_preemptive_output.txt", procs))
    
    threads.extend([t1, t2, t3, t4, t5, t6])
    
    for t in threads: t.start()
    for t in threads: t.join()
    print("Tum sonuclar dosyalarina kaydedildi.")