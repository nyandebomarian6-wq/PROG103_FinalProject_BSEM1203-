# charts.py
# This file handles all data visualizations for the Clinic Queue System
# Uses matplotlib to draw Bar Chart, Pie Chart and Line Graph

import tkinter as tk
from tkinter import ttk
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import database as db
from collections import Counter
from datetime import datetime

# ─── FUNCTION 1: Count patients by status ───
def count_by_status():
    patients = db.get_all_patients()
    statuses = [p[6] for p in patients]
    counter = Counter(statuses)
    return counter

# ─── FUNCTION 2: Count patients by gender ───
def count_by_gender():
    patients = db.get_all_patients()
    genders = [p[2] for p in patients]
    counter = Counter(genders)
    return counter

# ─── FUNCTION 3: Count patients by month ───
def count_by_month():
    patients = db.get_all_patients()
    months = []
    for p in patients:
        try:
            date = datetime.strptime(p[7], "%Y-%m-%d")
            months.append(date.strftime("%b %Y"))
        except:
            pass
    counter = Counter(months)
    sorted_months = sorted(counter.keys(),
                           key=lambda x: datetime.strptime(x, "%b %Y"))
    return sorted_months, [counter[m] for m in sorted_months]

# ─── FUNCTION 4: Draw bar chart ───
def draw_bar_chart(frame):
    counter = count_by_status()
    statuses = list(counter.keys())
    counts = list(counter.values())
    colors = []
    for s in statuses:
        if s == "Active":
            colors.append("#388e3c")
        elif s == "Inactive":
            colors.append("#d32f2f")
        else:
            colors.append("#f57c00")

    fig, ax = plt.subplots(figsize=(5, 3.5))
    bars = ax.bar(statuses, counts, color=colors, width=0.5)
    ax.set_title("Patients by Status", fontsize=13, fontweight="bold")
    ax.set_xlabel("Status")
    ax.set_ylabel("Number of Patients")
    for bar, count in zip(bars, counts):
        ax.text(bar.get_x() + bar.get_width() / 2,
                bar.get_height() + 0.1,
                str(count), ha="center", va="bottom", fontsize=11)
    fig.tight_layout()
    canvas = FigureCanvasTkAgg(fig, master=frame)
    canvas.draw()
    canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)

# ─── FUNCTION 5: Draw pie chart ───
def draw_pie_chart(frame):
    counter = count_by_gender()
    labels = list(counter.keys())
    sizes = list(counter.values())
    colors = ["#1a73e8", "#e91e63", "#ff9800"]
    explode = [0.05] * len(labels)

    fig, ax = plt.subplots(figsize=(5, 3.5))
    ax.pie(sizes, labels=labels, colors=colors,
           explode=explode, autopct="%1.1f%%",
           startangle=140, textprops={"fontsize": 11})
    ax.set_title("Patients by Gender", fontsize=13, fontweight="bold")
    fig.tight_layout()
    canvas = FigureCanvasTkAgg(fig, master=frame)
    canvas.draw()
    canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)

# ─── FUNCTION 6: Draw line graph ───
def draw_line_graph(frame):
    months, counts = count_by_month()

    fig, ax = plt.subplots(figsize=(6, 3.5))
    ax.plot(months, counts, marker="o", color="#1a73e8",
            linewidth=2, markersize=7)
    ax.fill_between(months, counts, alpha=0.15, color="#1a73e8")
    ax.set_title("Monthly Patient Registrations", fontsize=13, fontweight="bold")
    ax.set_xlabel("Month")
    ax.set_ylabel("Number of Patients")
    plt.xticks(rotation=30, ha="right", fontsize=9)
    for i, (m, c) in enumerate(zip(months, counts)):
        ax.text(i, c + 0.1, str(c), ha="center",
                va="bottom", fontsize=9)
    fig.tight_layout()
    canvas = FigureCanvasTkAgg(fig, master=frame)
    canvas.draw()
    canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)

# ─── FUNCTION 7: Show all charts in one window ───
def show_charts():
    win = tk.Toplevel()
    win.title("Data Visualization - Charts")
    win.geometry("1050x480")
    win.configure(bg="#f0f4f8")

    tk.Label(win, text="📊 Data Visualization Dashboard",
             font=("Arial", 14, "bold"),
             bg="#f0f4f8").pack(pady=10)

    charts_frame = tk.Frame(win, bg="#f0f4f8")
    charts_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)

    # Three columns - one for each chart
    bar_frame = tk.LabelFrame(charts_frame, text="Bar Chart",
                               bg="#f0f4f8", font=("Arial", 10, "bold"))
    bar_frame.grid(row=0, column=0, padx=8, pady=5, sticky="nsew")

    pie_frame = tk.LabelFrame(charts_frame, text="Pie Chart",
                               bg="#f0f4f8", font=("Arial", 10, "bold"))
    pie_frame.grid(row=0, column=1, padx=8, pady=5, sticky="nsew")

    line_frame = tk.LabelFrame(charts_frame, text="Line Graph",
                                bg="#f0f4f8", font=("Arial", 10, "bold"))
    line_frame.grid(row=0, column=2, padx=8, pady=5, sticky="nsew")

    charts_frame.columnconfigure(0, weight=1)
    charts_frame.columnconfigure(1, weight=1)
    charts_frame.columnconfigure(2, weight=1)

    draw_bar_chart(bar_frame)
    draw_pie_chart(pie_frame)
    draw_line_graph(line_frame)