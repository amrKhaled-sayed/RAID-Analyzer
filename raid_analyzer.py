import threading
import time

import gradio as gr
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

# level: (number of disks, I/Os needed for one write)
RAID = {"No RAID": (1, 1), "RAID 1": (2, 2), "RAID 6": (4, 6)}
P = 0.05  # chance that one disk fails


def reliability(level):
    """Chance that the data survives."""
    if level == "No RAID":
        return 1 - P
    if level == "RAID 1":                      # lost only if both disks fail
        return 1 - P**2
    return 1 - 4 * P**3 * (1 - P) - P**4       # RAID 6: lost if 3 or 4 fail


def disk(count):
    for _ in range(count):
        time.sleep(0.002)                      # one I/O takes 2 ms


def access_time(ios, disks):
    """Each thread is one disk."""
    threads = [threading.Thread(target=disk, args=(ios // disks,)) for _ in range(disks)]
    start = time.time()
    for t in threads:
        t.start()
    for t in threads:
        t.join()
    return time.time() - start


def simulate(file, choice):
    if file is None:
        raise gr.Error("Choose a CSV file first.")

    # 1. Fill missing values with the mean
    data = np.array(pd.read_csv(file)[["temperature", "humidity"]], dtype=float)
    missing = np.isnan(data)
    data = np.where(missing, np.nanmean(data, axis=0), data)
    real = 100 * (1 - missing.mean())          # % of values the sensor recorded

    # 2. Reliability and IOPS for each level
    levels = ["No RAID", choice] if choice != "All" else list(RAID)
    rel, iops = [], []
    report = f"Missing values filled: {missing.sum()}\nRecorded data: {real:.2f}%\n"
    for level in levels:
        disks, write_cost = RAID[level]
        read = access_time(200, disks)
        write = access_time(200 * write_cost, disks)
        rel.append(real * reliability(level))
        iops.append((200 / read + 200 / write) / 2)
        report += (f"\n{level}: reliability {rel[-1]:.2f}%, "
                   f"read {read:.2f} s, write {write:.2f} s, average IOPS {iops[-1]:.0f}")

    # 3. Two graphs
    fig, (a, b) = plt.subplots(1, 2, figsize=(10, 4))
    a.bar(levels, rel)
    a.set_title("Reliability (%)")
    b.bar(levels, iops)
    b.set_title("Average IOPS")
    plt.close(fig)
    return fig, report


gr.Interface(
    fn=simulate,
    inputs=[gr.File(label="Dataset (CSV)"),
            gr.Dropdown(["All", "RAID 1", "RAID 6"], value="All", label="RAID level")],
    outputs=[gr.Plot(label="Graphs"), gr.Textbox(label="Report")],
    title="Sensor Data Reliability Analyzer",
    submit_btn="Simulate",
    flagging_mode="never",
).launch()
