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
        for p in procs[:]:
            if p["arrival"] <= time:
                ready.append(p)
                procs.remove(p)

        if ready:
            p = ready.pop(0)
            p_id = p["id"]

            if last_p_id is not None and last_p_id != p_id:
                time += cs_time
                total_cs += 1

            run_time = min(remaining_burst[p_id], quantum)
            start = time
            time += run_time
            remaining_burst[p_id] -= run_time
            
            schedule.append((start, time, p_id))
            last_p_id = p_id

            for next_p in procs[:]:
                if next_p["arrival"] <= time:
                    ready.append(next_p)
                    procs.remove(next_p)

            if remaining_burst[p_id] > 0:
                ready.append(p)
            else:
                finish_times[p_id] = time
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

    import csv
from collections import deque

# -----------------------------
# CSV OKUMA
# -----------------------------
def read_processes(file_path):
    processes = []
    with open(file_path, newline="", encoding="utf-8") as csvfile:
        reader = csv.DictReader(csvfile)
        for row in reader:
            processes.append({
                "id": row["Process_ID"],
                "arrival": int(row["Arrival_Time"]),
                "burst": int(row["CPU_Burst_Time"]),
                "remaining": int(row["CPU_Burst_Time"])
            })
    return processes


# -----------------------------
# ROUND ROBIN
# -----------------------------
def round_robin(processes, quantum=1):
    time = 0
    queue = deque()
    schedule = []
    finish_times = {}
    processes = sorted(processes, key=lambda x: x["arrival"])
    i = 0

    while queue or i < len(processes):

        while i < len(processes) and processes[i]["arrival"] <= time:
            queue.append(processes[i])
            i += 1

        if queue:
            p = queue.popleft()
            start = time
            run = min(quantum, p["remaining"])
            time += run
            p["remaining"] -= run

            schedule.append((start, time, p["id"]))

            while i < len(processes) and processes[i]["arrival"] <= time:
                queue.append(processes[i])
                i += 1

            if p["remaining"] > 0:
                queue.append(p)
            else:
                finish_times[p["id"]] = time
        else:
            time += 1

    return schedule, finish_times


# -----------------------------
# METRIKLER
# -----------------------------
def calculate_times(processes, finish_times):
    waiting = []
    turnaround = []
    for p in processes:
        t = finish_times[p["id"]] - p["arrival"]
        w = t - p["burst"]
        waiting.append(w)
        turnaround.append(t)
    return waiting, turnaround


def calculate_throughput(finish_times, times):
    return {t: sum(1 for f in finish_times.values() if f <= t) for t in times}


def cpu_utilization(schedule):
    busy = sum(s[1] - s[0] for s in schedule)
    total = schedule[-1][1]
    return (busy / total) * 100


def context_switch(schedule):
    count = 0
    prev = None
    for s in schedule:
        if prev and prev != s[2]:
            count += 1
        prev = s[2]
    return count


# -----------------------------
# MAIN
# -----------------------------
if __name__ == "__main__":
    print("ROUND ROBIN CASE 2 basladi")

    processes = read_processes("odev1_case2.csv")
    schedule, finish_times = round_robin(processes, quantum=1)

    waiting, turnaround = calculate_times(processes, finish_times)
    throughput = calculate_throughput(finish_times, [50, 100, 150, 200])
    cpu = cpu_utilization(schedule)
    switches = context_switch(schedule)

    output = ""
    output += "ALGORITHM: ROUND ROBIN (CASE 2)\n\n"

    output += "ZAMAN TABLOSU\n"
    for s in schedule:
        output += f"[{s[0]}] -- {s[2]} -- [{s[1]}]\n"

    output += "\nBEKLEME SURESI\n"
    output += f"Ortalama: {sum(waiting)/len(waiting)}\n"
    output += f"Maksimum: {max(waiting)}\n"

    output += "\nTAMAMLANMA SURESI\n"
    output += f"Ortalama: {sum(turnaround)/len(turnaround)}\n"
    output += f"Maksimum: {max(turnaround)}\n"

    output += "\nTHROUGHPUT\n"
    for t, v in throughput.items():
        output += f"T={t} -> {v} is tamamlandi\n"

    output += "\nCPU VERIMLILIGI\n"
    output += f"%{cpu:.2f}\n"

    output += "\nBAGLAM DEGISTIRME SAYISI\n"
    output += f"{switches}\n"

    print(output)

    with open("round_robin_case2_output.txt", "w", encoding="utf-8") as f:
        f.write(output)

    print("ROUND ROBIN CASE 2 bitti")
