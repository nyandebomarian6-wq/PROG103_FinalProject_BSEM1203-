# pdf_report.py
# This file generates downloadable PDF reports
# Uses reportlab library to create professional PDF documents

import tkinter as tk
from tkinter import ttk, messagebox
import database as db
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.units import cm
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle
from reportlab.platypus import Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from datetime import datetime, date, timedelta
import os

# ─── FUNCTION 1: Filter patients by date range ───
def get_patients_by_range(start_date, end_date):
    patients = db.get_all_patients()
    filtered = []
    for p in patients:
        try:
            patient_date = datetime.strptime(p[7], "%Y-%m-%d").date()
            if start_date <= patient_date <= end_date:
                filtered.append(p)
        except:
            pass
    return filtered

# ─── FUNCTION 2: Get date range based on report type ───
def get_date_range(report_type):
    today = date.today()
    if report_type == "Weekly":
        start = today - timedelta(days=7)
        return start, today
    elif report_type == "Monthly":
        start = today.replace(day=1)
        return start, today
    elif report_type == "Yearly":
        start = today.replace(month=1, day=1)
        return start, today
    else:
        return today, today

# ─── FUNCTION 3: Count summary statistics ───
def get_summary(patients):
    total = len(patients)
    active = sum(1 for p in patients if p[6] == "Active")
    inactive = sum(1 for p in patients if p[6] == "Inactive")
    pending = sum(1 for p in patients if p[6] == "Pending")
    male = sum(1 for p in patients if p[2] == "Male")
    female = sum(1 for p in patients if p[2] == "Female")
    return {
        "Total": total,
        "Active": active,
        "Inactive": inactive,
        "Pending": pending,
        "Male": male,
        "Female": female
    }

# ─── FUNCTION 4: Generate the PDF file ───
def generate_pdf(report_type):
    start_date, end_date = get_date_range(report_type)
    patients = get_patients_by_range(start_date, end_date)
    summary = get_summary(patients)

    filename = f"Clinic_{report_type}_Report_{date.today()}.pdf"
    doc = SimpleDocTemplate(filename, pagesize=A4,
                            rightMargin=1.5*cm, leftMargin=1.5*cm,
                            topMargin=2*cm, bottomMargin=2*cm)

    styles = getSampleStyleSheet()
    elements = []

    # ── Title ──
    title_style = ParagraphStyle("title",
                                  fontSize=18,
                                  fontName="Helvetica-Bold",
                                  alignment=1,
                                  textColor=colors.HexColor("#1a73e8"),
                                  spaceAfter=6)
    elements.append(Paragraph("🏥 Clinic Queue System", title_style))

    sub_style = ParagraphStyle("sub",
                                fontSize=13,
                                fontName="Helvetica-Bold",
                                alignment=1,
                                spaceAfter=4)
    elements.append(Paragraph(f"{report_type} Patient Report", sub_style))

    info_style = ParagraphStyle("info",
                                 fontSize=10,
                                 fontName="Helvetica",
                                 alignment=1,
                                 textColor=colors.gray,
                                 spaceAfter=16)
    elements.append(Paragraph(
        f"Date Range: {start_date} to {end_date} &nbsp;&nbsp;|&nbsp;&nbsp; "
        f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}",
        info_style))
    elements.append(Spacer(1, 0.3*cm))

    # ── Summary statistics table ──
    summary_data = [
        ["Total Patients", "Active", "Inactive", "Pending", "Male", "Female"],
        [str(summary["Total"]), str(summary["Active"]),
         str(summary["Inactive"]), str(summary["Pending"]),
         str(summary["Male"]), str(summary["Female"])]
    ]
    summary_table = Table(summary_data, colWidths=[3*cm]*6)
    summary_table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#1a73e8")),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
        ("FONTSIZE", (0, 0), (-1, -1), 10),
        ("ALIGN", (0, 0), (-1, -1), "CENTER"),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1),
         [colors.HexColor("#e8f0fe"), colors.white]),
        ("GRID", (0, 0), (-1, -1), 0.5, colors.HexColor("#cccccc")),
        ("ROWHEIGHT", (0, 0), (-1, -1), 22),
    ]))
    elements.append(summary_table)
    elements.append(Spacer(1, 0.5*cm))

    # ── Section heading ──
    elements.append(Paragraph("Patient Records",
                               ParagraphStyle("heading",
                                              fontSize=12,
                                              fontName="Helvetica-Bold",
                                              spaceAfter=8,
                                              textColor=colors.HexColor("#1a73e8"))))

    # ── Patient records table ──
    if patients:
        table_data = [["ID", "Full Name", "Gender",
                        "Age", "Complaint", "Contact",
                        "Status", "Date"]]
        for p in patients:
            table_data.append([
                str(p[0]), p[1], p[2],
                str(p[3]), p[4], p[5],
                p[6], p[7]
            ])

        col_widths = [1*cm, 3.5*cm, 2*cm,
                      1.2*cm, 3.5*cm, 2.5*cm,
                      2*cm, 2.3*cm]
        records_table = Table(table_data, colWidths=col_widths)
        records_table.setStyle(TableStyle([
            ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#1a73e8")),
            ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
            ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
            ("FONTSIZE", (0, 0), (-1, -1), 8),
            ("ALIGN", (0, 0), (-1, -1), "CENTER"),
            ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
            ("ROWBACKGROUNDS", (0, 1), (-1, -1),
             [colors.HexColor("#f5f5f5"), colors.white]),
            ("GRID", (0, 0), (-1, -1), 0.4, colors.HexColor("#cccccc")),
            ("ROWHEIGHT", (0, 0), (-1, -1), 18),
        ]))
        elements.append(records_table)
    else:
        elements.append(Paragraph(
            f"No patient records found for this {report_type.lower()} period.",
            styles["Normal"]))

    # ── Footer ──
    elements.append(Spacer(1, 0.8*cm))
    footer_style = ParagraphStyle("footer",
                                   fontSize=8,
                                   fontName="Helvetica",
                                   alignment=1,
                                   textColor=colors.gray)
    elements.append(Paragraph(
        "Clinic Queue System — Freetown, Sierra Leone | "
        "Limkokwing University | PROG103",
        footer_style))

    doc.build(elements)
    return filename

# ─── FUNCTION 5: Show PDF report window ───
def show_pdf_window():
    win = tk.Toplevel()
    win.title("Generate PDF Report")
    win.geometry("380x280")
    win.configure(bg="#f0f4f8")
    win.resizable(False, False)

    tk.Label(win, text="📄 Generate PDF Report",
             font=("Arial", 14, "bold"),
             bg="#f0f4f8").pack(pady=15)

    tk.Label(win, text="Select Report Type:",
             font=("Arial", 11),
             bg="#f0f4f8").pack()

    report_type = ttk.Combobox(win,
                                values=["Weekly", "Monthly", "Yearly"],
                                width=20, state="readonly",
                                font=("Arial", 11))
    report_type.set("Monthly")
    report_type.pack(pady=10)

    result_label = tk.Label(win, text="", bg="#f0f4f8",
                             font=("Arial", 10), fg="#388e3c",
                             wraplength=340)
    result_label.pack(pady=5)

    def create_pdf():
        rtype = report_type.get()
        result_label.config(text="Generating PDF please wait...",
                            fg="#1a73e8")
        win.update()
        try:
            filename = generate_pdf(rtype)
            result_label.config(
                text=f"✅ PDF saved as:\n{filename}\n"
                     f"Check your ClinicQueueSystem folder!",
                fg="#388e3c")
            messagebox.showinfo("Success",
                                f"PDF Report generated!\n\nFile: {filename}")
        except Exception as e:
            result_label.config(text=f"❌ Error: {str(e)}", fg="#d32f2f")
            messagebox.showerror("Error", f"Could not generate PDF:\n{str(e)}")

    tk.Button(win, text="📄 Generate PDF", bg="#c62828", fg="white",
              font=("Arial", 12), width=18,
              command=create_pdf).pack(pady=10)

    tk.Button(win, text="Open Folder", bg="#455a64", fg="white",
              font=("Arial", 10), width=18,
              command=lambda: os.startfile(os.getcwd())).pack(pady=5)