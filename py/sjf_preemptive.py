import csv

def read_processes(file_path):
    processes = []
    with open(file_path, newline='', encoding='utf-8') as csvfile:
        reader = csv.DictReader(csvfile)
        for row in reader:
            processes.append({
                "id": row["Process_ID"],
                "arrival": int(row["Arrival_Time"]),
                "burst": int(row["CPU_Burst_Time"]),
                "remaining": int(row["CPU_Burst_Time"]),
                "priority": row["Priority"]
            })
    return processes


def sjf_preemptive(processes):
    time = 0
    completed = 0
    n = len(processes)
    schedule = []
    finish_times = {}
    current = None

    while completed < n:
        ready = [p for p in processes if p["arrival"] <= time and p["remaining"] > 0]

        if ready:
            ready.sort(key=lambda x: x["remaining"])
            p = ready[0]

            if current != p["id"]:
                schedule.append((time, time + 1, p["id"]))
            else:
                last = schedule.pop()
                schedule.append((last[0], last[1] + 1, p["id"]))

            p["remaining"] -= 1
            current = p["id"]

            if p["remaining"] == 0:
                finish_times[p["id"]] = time + 1
                completed += 1
        else:
            if not schedule or schedule[-1][2] != "IDLE":
                schedule.append((time, time + 1, "IDLE"))
            else:
                last = schedule.pop()
                schedule.append((last[0], last[1] + 1, "IDLE"))

            current = None

        time += 1

    return schedule, finish_times


def calculate_times(processes, finish_times):
    waiting_times = []
    turnaround_times = []

    for p in processes:
        turnaround = finish_times[p["id"]] - p["arrival"]
        waiting = turnaround - p["burst"]
        waiting_times.append(waiting)
        turnaround_times.append(turnaround)

    return waiting_times, turnaround_times


def calculate_throughput(finish_times, time_points):
    result = {}
    for t in time_points:
        result[t] = sum(1 for f in finish_times.values() if f <= t)
    return result


def calculate_cpu_utilization(schedule):
    busy = sum(s[1] - s[0] for s in schedule if s[2] != "IDLE")
    total = schedule[-1][1]
    return (busy / total) * 100


def calculate_context_switch(schedule):
    switches = 0
    prev = None
    for s in schedule:
        if s[2] != "IDLE":
            if prev and prev != s[2]:
                switches += 1
            prev = s[2]
    return switches


if __name__ == "__main__":
    processes = read_processes("odev1_case1.csv")

    schedule, finish_times = sjf_preemptive(processes)
    waiting_times, turnaround_times = calculate_times(processes, finish_times)
    throughput = calculate_throughput(finish_times, [50, 100, 150, 200])
    cpu_util = calculate_cpu_utilization(schedule)
    context_switch = calculate_context_switch(schedule)

    output = ""
    output += "ALGORITHM: PREEMPTIVE SJF (SRTF)\n\n"

    output += "ZAMAN TABLOSU\n"
    for s in schedule:
        output += f"[{s[0]}] -- {s[2]} -- [{s[1]}]\n"

    output += "\nBEKLEME SÜRELERİ\n"
    output += f"Ortalama: {sum(waiting_times)/len(waiting_times)}\n"
    output += f"Maksimum: {max(waiting_times)}\n"

    output += "\nTURNAROUND SÜRELERİ\n"
    output += f"Ortalama: {sum(turnaround_times)/len(turnaround_times)}\n"
    output += f"Maksimum: {max(turnaround_times)}\n"

    output += "\nTHROUGHPUT\n"
    for t, v in throughput.items():
        output += f"T={t} -> {v} process tamamlandı\n"

    output += "\nCPU UTILIZATION\n"
    output += f"%{cpu_util:.2f}\n"

    output += "\nCONTEXT SWITCH SAYISI\n"
    output += f"{context_switch}\n"

    print(output)

    with open("sjf_preemptive_output.txt", "w", encoding="utf-8") as f:
        f.write(output)


# ================== CASE 2 ==================

print("SJF PREEMPTIVE CASE 2 basladi")

processes = read_processes("odev1_case2.csv")
schedule, finish_times = sjf_preemptive(processes)

waiting_times, turnaround_times = calculate_times(processes, finish_times)
throughput = calculate_throughput(finish_times, [50, 100, 150, 200])
cpu_util = calculate_cpu_utilization(schedule)
context_switch = calculate_context_switch(schedule)

output = "ALGORITHM: PREEMPTIVE SJF (CASE 2)\n\n"

output += "a) ZAMAN TABLOSU\n"
for s in schedule:
    output += f"[{s[0]}]--{s[2]}--[{s[1]}]\n"

output += f"\nb) BEKLEME SURESI\nOrtalama: {sum(waiting_times)/len(waiting_times):.3f}\n"
output += f"Maksimum: {max(waiting_times)}\n"

output += f"\nc) TAMAMLANMA SURESI\nOrtalama: {sum(turnaround_times)/len(turnaround_times):.3f}\n"
output += f"Maksimum: {max(turnaround_times)}\n"

output += "\nd) THROUGHPUT\n"
for t, v in throughput.items():
    output += f"T={t} -> {v} is tamamlandi\n"

output += f"\ne) ORTALAMA CPU VERIMLILIGI: %{cpu_util:.2f}\n"
output += f"f) TOPLAM BAGLAM DEGISTIRME SAYISI: {context_switch}\n"

with open("sjf_preemptive_case2_output.txt", "w", encoding="utf-8") as f:
    f.write(output)

print("SJF PREEMPTIVE CASE 2 bitti")
