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
                "priority": row["Priority"]
            })
    return processes


def sjf_nonpreemptive(processes):
    ...
    time = 0
    completed = []
    schedule = []
    finish_times = {}
    ready_queue = []
    processes = processes.copy()

    while processes or ready_queue:
        for p in processes[:]:
            if p["arrival"] <= time:
                ready_queue.append(p)
                processes.remove(p)

        if ready_queue:
            ready_queue.sort(key=lambda x: x["burst"])
            p = ready_queue.pop(0)

            start = time
            end = start + p["burst"]
            schedule.append((start, end, p["id"]))
            finish_times[p["id"]] = end
            time = end
            completed.append(p)
        else:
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
        count = 0
        for finish in finish_times.values():
            if finish <= t:
                count += 1
        result[t] = count
    return result


def calculate_cpu_utilization(schedule):
    busy = 0
    total = schedule[-1][1]

    for s in schedule:
        busy += (s[1] - s[0])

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

    schedule, finish_times = sjf_nonpreemptive(processes.copy())
    waiting_times, turnaround_times = calculate_times(processes, finish_times)
    throughput = calculate_throughput(finish_times, [50, 100, 150, 200])
    cpu_util = calculate_cpu_utilization(schedule)
    context_switch = calculate_context_switch(schedule)

    output = ""
    output += "ALGORITHM: NON-PREEMPTIVE SJF\n\n"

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

    with open("sjf_nonpreemptive_output.txt", "w", encoding="utf-8") as f:
        f.write(output)


if __name__ == "__main__":

    processes = read_processes("odev1_case2.csv")

    schedule, finish_times = sjf_nonpreemptive(processes)

    waiting_times, turnaround_times = calculate_times(processes, finish_times)
    throughput = calculate_throughput(finish_times, [50, 100, 150, 200])
    cpu_util = calculate_cpu_utilization(schedule)
    context_switch = calculate_context_switch(schedule)

    output = "ALGORITHM: NON-PREEMPTIVE SJF (CASE 2)\n\n"

    output += "a) ZAMAN TABLOSU\n"
    for s in schedule:
        output += f"[{s[0]}]--{s[2]}--[{s[1]}]\n"

    output += f"\nb) BEKLEME SURESI\nOrtalama: {sum(waiting_times)/len(waiting_times)}\n"
    output += f"Maksimum: {max(waiting_times)}\n"

    output += f"\nc) TAMAMLANMA SURESI\nOrtalama: {sum(turnaround_times)/len(turnaround_times)}\n"
    output += f"Maksimum: {max(turnaround_times)}\n"

    output += "\nd) THROUGHPUT\n"
    for t, v in throughput.items():
        output += f"T={t} -> {v} is tamamlandi\n"

    output += f"\ne) ORTALAMA CPU VERIMLILIGI: %{cpu_util:.2f}\n"
    output += f"f) TOPLAM BAGLAM DEGISTIRME SAYISI: {context_switch}\n"

    with open("sjf_nonpreemptive_case2_output.txt", "w", encoding="utf-8") as f:
        f.write(output)
