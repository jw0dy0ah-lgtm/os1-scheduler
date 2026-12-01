import matplotlib.pyplot as plt

# Read processes from input.txt

processes = []

with open("input.txt", "r") as file:

    n = int(file.readline())

    for i in range(n):

        data = file.readline().split()

        process = {

            "pid": data[0],
            "arrival": int(data[1]),

            "burst": int(data[2])

        }

        processes.append(process)

# FCFS Scheduling

def fcfs(processes):

    remaining = sorted(processes, key=lambda x: x["arrival"])

    current_time = 0

    schedule = []

    for p in remaining:

        start = max(current_time, p["arrival"])

        finish = start + p["burst"]

        schedule.append({

            "pid": p["pid"],

            "start": start,

            "finish": finish,

            "burst": p["burst"],

            "waiting": start - p["arrival"],

            "turnaround": finish - p["arrival"],

            "response": start - p["arrival"]

        })

        current_time = finish

    return schedule

# SJF Scheduling (Non-Preemptive)

def sjf(processes):

    remaining = processes.copy()

    current_time = 0

    schedule = []

    while remaining:

        ready = [

            p for p in remaining

            if p["arrival"] <= current_time

        ]

        if not ready:

            current_time = min(p["arrival"] for p in remaining)

            continue

        p = min(ready, key=lambda x: x["burst"])

        start = current_time

        finish = start + p["burst"]

        schedule.append({

            "pid": p["pid"],  

            "start": start,

            "finish": finish,

            "burst": p["burst"],

            "waiting": start - p["arrival"],

            "turnaround": finish - p["arrival"],

            "response": start - p["arrival"]

        })

        current_time = finish

        remaining.remove(p)

    return schedule

# Draw Gantt Chart

def draw_gantt_chart(schedule, title):

    fig, ax = plt.subplots(figsize=(10, 3))

    for p in schedule:

        ax.barh(

            p["pid"],

            p["burst"],

            left=p["start"],

            edgecolor="black"

        )

        ax.text(

            p["start"] + p["burst"] / 2,

            p["pid"],

            p["pid"],

            ha="center",

            va="center"

        )

    ax.set_xlabel("Time")

    ax.set_ylabel("Processes")

    ax.set_title(title)

    ax.grid(axis="x")

    plt.tight_layout()

    plt.show()

# Display Results

def display_results(schedule, title):

    print("\n", title)

    print("-" * 65)

    total_waiting = 0

    total_turnaround = 0

    total_response = 0

    for p in schedule:

        print(

            p["pid"],

            "Waiting:", p["waiting"],

            "Turnaround:", p["turnaround"],

            "Response:", p["response"]

        )

        total_waiting += p["waiting"]

        total_turnaround += p["turnaround"]

        total_response += p["response"]

    count = len(schedule)

    print("-" * 65)

    print("Average Waiting Time:", total_waiting / count)

    print("Average Turnaround Time:", total_turnaround / count)

    print("Average Response Time:", total_response / count)

# Run Algorithms

fcfs_schedule = fcfs(processes)

sjf_schedule = sjf(processes)

display_results(fcfs_schedule, "FCFS Scheduling")

display_results(sjf_schedule, "SJF Scheduling")

draw_gantt_chart(fcfs_schedule, "FCFS Gantt Chart")

draw_gantt_chart(sjf_schedule, "SJF Gantt Chart")


# Compare Algorithms

def compare_algorithms(fcfs_schedule, sjf_schedule):

    fcfs_waiting = sum(p["waiting"] for p in fcfs_schedule) / len(fcfs_schedule)

    sjf_waiting = sum(p["waiting"] for p in sjf_schedule) / len(sjf_schedule)

    fcfs_turnaround = sum(p["turnaround"] for p in fcfs_schedule) / len(fcfs_schedule)

    sjf_turnaround = sum(p["turnaround"] for p in sjf_schedule) / len(sjf_schedule)

    fcfs_response = sum(p["response"] for p in fcfs_schedule) / len(fcfs_schedule)

    sjf_response = sum(p["response"] for p in sjf_schedule) / len(sjf_schedule)

    print("\n===== ALGORITHMS COMPARISON =====")

    print("Waiting Time:")

    print("FCFS:", fcfs_waiting)

    print("SJF:", sjf_waiting)

    print("\nTurnaround Time:")

    print("FCFS:", fcfs_turnaround)

    print("SJF:", sjf_turnaround)

    print("\nResponse Time:")

    print("FCFS:", fcfs_response)

    print("SJF:", sjf_response)

    print("\n===== CONCLUSION =====")

    if sjf_waiting < fcfs_waiting:

        print("SJF has lower Average Waiting Time.")

    elif fcfs_waiting < sjf_waiting:

        print("FCFS has lower Average Waiting Time.")

    else:

        print("Both algorithms have equal Average Waiting Time.")

compare_algorithms(fcfs_schedule, sjf_schedule)