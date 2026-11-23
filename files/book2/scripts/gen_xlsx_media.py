#!/usr/bin/env python3
"""Book 2 samples: spreadsheets, agent test emails, order-form PDFs, cartoon cat, skills, scripts."""
import os, random, datetime as dt, email.utils, uuid, subprocess
from email.message import EmailMessage
from zoneinfo import ZoneInfo
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.utils import get_column_letter
from openpyxl.comments import Comment

OUT = "Book2-Samples"
ET = ZoneInfo("America/New_York")
for sub in ["", "ch2.08-skills/video-brief", "ch2.08-skills/match-my-writing-style",
            "ch2.09-agent-test-emails", "ch2.10-images", "ch2.06-meeting"]:
    os.makedirs(os.path.join(OUT, sub), exist_ok=True)

ARIAL = "Arial"
HDR_FILL = PatternFill("solid", fgColor="2E5430")
HDR_FONT = Font(name=ARIAL, bold=True, color="FFFFFF")
BODY = Font(name=ARIAL)
thin = Side(style="thin", color="BFBFBF")

def style_header(ws, ncols, row=1):
    for c in range(1, ncols + 1):
        cell = ws.cell(row=row, column=c)
        cell.font, cell.fill = HDR_FONT, HDR_FILL
        cell.alignment = Alignment(vertical="center", wrap_text=True)
    ws.freeze_panes = ws.cell(row=row + 1, column=1)

def widths(ws, w):
    for i, x in enumerate(w, 1):
        ws.column_dimensions[get_column_letter(i)].width = x

def body_font(ws):
    for row in ws.iter_rows():
        for c in row:
            if c.font is None or not c.font.bold:
                c.font = Font(name=ARIAL, bold=c.font.bold if c.font else False,
                              color=c.font.color if c.font else None)

# ===================================================================== Ch 2.4 orders
random.seed(2026)
TODAY = dt.date(2026, 11, 23)
bakery = [("Sourdough loaf", 7.50, 18), ("Cinnamon rolls (box of 6)", 14.00, 12),
          ("Puff-puff (box of 12)", 10.00, 16), ("Meat pie", 4.50, 14), ("Chin chin (bag)", 6.00, 8),
          ("Chocolate fudge cake", 38.00, 12), ("Lemon drizzle cake", 32.00, 7),
          ("Red velvet cake", 42.00, 9), ("Carrot cake", 36.00, 6), ("Celebration cake (custom)", 95.00, 8)]
catering = [("Classic Buffet (per guest)", 25.00, 6), ("West African Feast (per guest)", 30.00, 7),
            ("Small Chops Reception (per guest)", 20.00, 6), ("Summer BBQ (per guest)", 28.00, 4),
            ("Breakfast platter (per guest)", 14.00, 4), ("Premium Plated Dinner (per guest)", 44.00, 2)]
first = ["Aisha", "Ben", "Carla", "Dev", "Emeka", "Fiona", "Grace", "Hector", "Ines", "Jamal", "Kemi",
         "Liam", "Maya", "Nate", "Olu", "Priya", "Quinn", "Rosa", "Sade", "Tom", "Uche", "Vera", "Will", "Yemi", "Zoe"]
last = ["Adams", "Baker", "Chen", "Diallo", "Evans", "Fischer", "Garcia", "Hughes", "Ibe", "Jones",
        "Khan", "Lopez", "Morris", "Nwosu", "Ortiz", "Patel", "Reed", "Silva", "Turner", "Walsh"]
companies = ["Harlow and Co", "Riverside Credit Union", "Short North Dental", "Maple Ridge PTA",
             "Linden Park Neighbors", "Hartwell & Co", "St. Anne's Church", "Bexley Rotary Club",
             "Columbus Book Club", "Greenway Architects"]
notes_bakery = ["", "", "", "", "", "Pick up after 4 p.m.", "No nuts please - allergy",
                "Gluten-free if possible", "Vegan please", "Deliver to back door", "Call on arrival", "Dairy-free"]
notes_cake = notes_bakery + ["Write 'Happy 40th Kemi' on top", "Birthday for a 6-year-old", "Extra icing"]
notes_catering = ["", "", "", "Two guests are vegan", "One guest has a severe nut allergy",
                  "3 gluten-free guests", "Mostly vegetarian group", "Need serving staff",
                  "Outdoor event, bring tables", "Halal meat only", "Kids' party - mild spice please",
                  "One coeliac guest", "Office lunch, set up by 11:30"]
month_w = {1: .6, 2: .7, 3: .8, 4: .9, 5: 1.1, 6: 1.5, 7: 1.3, 8: 1.2, 9: 1.0, 10: 1.0, 11: 1.1, 12: 1.6}
cat_month_w = {1: .4, 2: .5, 3: .7, 4: .9, 5: 1.3, 6: 2.8, 7: 1.5, 8: 1.4, 9: 1.0, 10: .9, 11: 1.0, 12: 2.2}

rows = []
d = dt.date(2026, 1, 2)
while d <= dt.date(2026, 11, 22):
    n_b = random.choices([0, 1, 2, 3], weights=[2, 4, 3, 1])[0]
    if d.weekday() == 6: n_b = 0
    n_b = round(n_b * month_w[d.month])
    for _ in range(n_b):
        p, price, w = random.choices(bakery, weights=[b[2] for b in bakery])[0]
        qty = random.choice([1, 1, 1, 2, 2, 3, 4, 6]) if price < 20 else random.choice([1, 1, 1, 2])
        rows.append([d, f"{random.choice(first)} {random.choice(last)}", p, "Bakery", qty, price,
                     d + dt.timedelta(days=random.randint(1, 10)), random.choice(notes_cake if "cake" in p else notes_bakery)])
    if random.random() < 0.22 * cat_month_w[d.month]:
        p, price, w = random.choices(catering, weights=[c[2] for c in catering])[0]
        rows.append([d, random.choice(companies + [f"{random.choice(first)} {random.choice(last)}"]),
                     p, "Catering", random.choice([20, 25, 30, 35, 40, 50, 60, 75, 80, 100, 120]), price,
                     d + dt.timedelta(days=random.randint(10, 45)), random.choice(notes_catering)])
    d += dt.timedelta(days=1)
rows.sort(key=lambda r: r[0])

late_planted = 0
for r in rows:
    deliv = r[6]
    if deliv < TODAY - dt.timedelta(days=30):
        st = random.choices(["Paid", "Delivered"], weights=[19, 1])[0]
    elif deliv < TODAY:
        st = random.choices(["Paid", "Delivered", "In progress"], weights=[5, 3, 1])[0]
        if st == "In progress": late_planted += 1
    else:
        st = random.choice(["New", "In progress"])
    r.insert(7, st)

def build_orders(path):
    wb = Workbook(); ws = wb.active; ws.title = "Orders"
    hdr = ["Order date", "Customer name", "Product", "Category", "Quantity", "Unit price (US$)",
           "Total (US$)", "Delivery date", "Status", "Customer notes"]
    ws.append(hdr)
    for i, r in enumerate(rows, start=2):
        od, cust, prod, cat, q, up, dd, st, note = r
        ws.append([od, cust, prod, cat, q, up, f"=E{i}*F{i}", dd, st, note])
        ws[f"A{i}"].number_format = ws[f"H{i}"].number_format = "yyyy-mm-dd"
        ws[f"F{i}"].number_format = ws[f"G{i}"].number_format = '"$"#,##0.00'
    style_header(ws, len(hdr))
    widths(ws, [12, 24, 34, 11, 10, 15, 13, 13, 12, 38])
    dv = DataValidation(type="list", formula1='"New,In progress,Delivered,Paid"', allow_blank=False)
    ws.add_data_validation(dv); dv.add(f"I2:I{len(rows)+1}")
    for row in ws.iter_rows(min_row=2):
        for c in row: c.font = BODY
    wb.save(path)

build_orders(os.path.join(OUT, "Funmi's Kitchen orders 2026.xlsx"))

# messy version: first quarter only, the way people really keep a sheet
wb = Workbook(); ws = wb.active; ws.title = "Orders 2026"
ws["A1"] = "FUNMI'S KITCHEN – ORDERS 2026"; ws["A1"].font = Font(name=ARIAL, bold=True, size=14)
ws.merge_cells("A1:F1")
ws["A2"] = "(keep this up to date!!)"; ws["A2"].font = Font(name=ARIAL, italic=True)
r = 4
fmt_cycle = [lambda x: f"{x.month}/{x.day}", lambda x: f"{x:%b} {x.day}", lambda x: x.isoformat(),
             lambda x: f"{x.day}/{x.month}/26", lambda x: x]
for m, name in [(1, "JANUARY"), (2, "FEBRUARY"), (3, "MARCH")]:
    ws.cell(r, 1, name).font = Font(name=ARIAL, bold=True, color="FFFFFF")
    ws.cell(r, 1).fill = PatternFill("solid", fgColor="7F6000")
    ws.merge_cells(start_row=r, start_column=1, end_row=r, end_column=6); r += 1
    for h, t in enumerate(["Date", "Who", "What", "Qty", "$$", "Done?"], 1):
        ws.cell(r, h, t).font = Font(name=ARIAL, bold=True)
    r += 1
    month_total = 0
    for k, row in enumerate([x for x in rows if x[0].month == m]):
        od, cust, prod, cat, q, up, dd, st, note = row
        what = prod + (f" - {note}" if note and k % 2 == 0 else "")
        if cat == "Catering": what = "CATERING: " + what
        amount = q * up; month_total += amount
        ws.cell(r, 1, fmt_cycle[k % 5](od))
        ws.cell(r, 2, cust.upper() if k % 7 == 0 else cust)
        ws.cell(r, 3, what)
        ws.cell(r, 4, q if k % 6 else f"{q} x")
        ws.cell(r, 5, f"${amount:,.2f}" if k % 3 == 0 else amount)
        ws.cell(r, 6, {"Paid": "yes", "Delivered": "delivered, not paid"}.get(st, st) if k % 4 else "✓")
        r += 1
        if k % 23 == 22: r += 1   # stray blank row
    ws.cell(r, 3, f"Total {name.title()}").font = Font(name=ARIAL, bold=True)
    ws.cell(r, 5, round(month_total, 2)).font = Font(name=ARIAL, bold=True)
    r += 2
widths(ws, [12, 24, 52, 7, 12, 18])
for row in ws.iter_rows():
    for c in row:
        if not (c.font and c.font.bold): c.font = BODY
wb.save(os.path.join(OUT, "Funmi's Kitchen orders 2026 (messy).xlsx"))

# ===================================================================== Ch 2.1 Wedding inquiries
inq = [
 ("2026-01-08", "Amara Okeke & Daniel Marsh", "2027-08-21", "The Orchard Barn at Willow Creek", 140, "West African Feast", "Dessert table", "Booked", "Venue contract received"),
 ("2026-01-19", "Sophie & James Turner", "2027-05-29", "Franklin Park Conservatory", 90, "Premium Plated Dinner", "Celebration cake", "Quote sent", ""),
 ("2026-02-02", "Ngozi Eze & Marcus Hill", "2027-06-12", "St. Anne's Church Hall", 200, "West African Feast", "Small chops on arrival", "Booked", "Two families - big crowd!"),
 ("2026-02-17", "Laura & Ken Brooks", "2027-04-17", "Backyard, Bexley", 45, "Small Chops Reception", "", "Quote sent", "Evening reception only"),
 ("2026-03-03", "Fatima Bello & Omar Diallo", "2027-07-10", "Hyatt Regency ballroom", 250, "West African Feast", "Dessert table, beverage station", "Tasting booked", "Halal only"),
 ("2026-03-21", "Chloe & Ryan Patel", "2027-09-18", "Stratford Ecological Center", 110, "Premium Plated Dinner", "Dessert table", "Inquiry", "Mostly vegetarian guests"),
 ("2026-04-05", "Hannah & Luis Garcia", "2027-06-26", "German Village Meeting Haus", 80, "Small Chops Reception", "Celebration cake", "Booked", ""),
 ("2026-04-22", "Tolu Adeyemi & Chris Reed", "2027-08-07", "The Orchard Barn at Willow Creek", 160, "West African Feast", "Dessert table", "Quote sent", "Wants jollof contest!"),
 ("2026-05-09", "Mia & Jacob Silva", "2027-10-02", "Private farm, Delaware OH", 120, "Classic Buffet", "", "Inquiry", ""),
 ("2026-05-30", "Rachel & Sam Kim", "2027-05-15", "Columbus Museum of Art", 75, "Premium Plated Dinner", "", "Declined", "Date clash"),
 ("2026-06-14", "Ada Nwosu & Peter Walsh", "2027-07-24", "St. Anne's Church Hall", 180, "West African Feast", "Small chops on arrival, dessert table", "Booked", ""),
 ("2026-06-29", "Ella & Noah Evans", "2027-09-04", "Backyard, Upper Arlington", 60, "Summer BBQ", "Celebration cake", "Quote sent", "Casual, outdoor"),
 ("2026-07-11", "Bisi Ojo & Henry Lopez", "2027-11-13", "Hilton Easton", 220, "West African Feast", "Beverage station", "Tasting booked", ""),
 ("2026-07-26", "Grace & Liam Hughes", "2027-06-05", "Franklin Park Conservatory", 100, "Premium Plated Dinner", "Dessert table", "Booked", "Gluten-free bride"),
 ("2026-08-08", "Zara & Ethan Morris", "2027-05-22", "Short North loft", 50, "Small Chops Reception", "", "Inquiry", "Cocktail-style"),
 ("2026-08-23", "Kemi Ibe & Josh Chen", "2027-08-28", "The Orchard Barn at Willow Creek", 130, "West African Feast", "Dessert table", "Quote sent", ""),
 ("2026-09-06", "Olivia & Max Fischer", "2027-10-16", "Ohio Statehouse atrium", 95, "Premium Plated Dinner", "Celebration cake", "Quote sent", ""),
 ("2026-09-19", "Lily & Ben Adams", "2027-04-24", "Church basement, Clintonville", 70, "Classic Buffet", "Celebration cake", "Inquiry", "Tight budget"),
 ("2026-10-03", "Funke Ade & David Ortiz", "2027-09-25", "Hyatt Regency ballroom", 240, "West African Feast", "Small chops on arrival", "Inquiry", ""),
 ("2026-10-17", "Nina & Paul Khan", "2027-06-19", "Backyard, Worthington", 55, "Small Chops Reception", "Dessert table", "Inquiry", "Evening, fairy lights"),
 ("2026-10-30", "Ruby & Tom Jones", "2027-07-31", "Stratford Ecological Center", 85, "Garden Vegetarian", "", "Inquiry", "Fully vegetarian wedding"),
 ("2026-11-07", "Ivy & Sean Baker", "2027-10-09", "Private farm, Delaware OH", 105, "Premium Plated Dinner", "Dessert table", "Inquiry", ""),
 ("2026-11-14", "Temi Lawal & Owen Price", "2027-08-14", "St. Anne's Church Hall", 150, "West African Feast", "", "Inquiry", ""),
 ("2026-11-20", "Jade & Leo Murphy", "2027-05-08", "German Village Meeting Haus", 65, "Small Chops Reception", "", "Inquiry", "Brunch reception"),
]
wb = Workbook(); ws = wb.active; ws.title = "Inquiries"
hdr = ["Inquiry date", "Couple", "Wedding date", "Venue", "Guests", "Menu option", "Add-ons", "Status", "Notes"]
ws.append(hdr)
for i, x in enumerate(inq, 2):
    ws.append([dt.date.fromisoformat(x[0]), x[1], dt.date.fromisoformat(x[2]), *x[3:]])
    ws[f"A{i}"].number_format = ws[f"C{i}"].number_format = "yyyy-mm-dd"
style_header(ws, len(hdr)); widths(ws, [12, 30, 13, 34, 8, 24, 34, 14, 30])
for row in ws.iter_rows(min_row=2):
    for c in row: c.font = BODY
wb.save(os.path.join(OUT, "Wedding inquiries.xlsx"))

# ===================================================================== Ch 2.5 Q3 requests data
wb = Workbook(); ws = wb.active; ws.title = "Monthly requests"
hdr = ["Month", "Ad-hoc reports", "Dashboard changes", "Data extracts", "Forecasts", "Total requests",
       "Median turnaround (working days)", "Open at month end", "Analysts (FTE)"]
ws.append(hdr)
data = [("Jul 2025", 82, 41, 55, 20, 3.0, 10, 4), ("Aug 2025", 80, 40, 56, 20, 3.1, 11, 4),
        ("Sep 2025", 88, 44, 60, 24, 3.2, 12, 4),
        ("Jan 2026", 90, 47, 62, 21, 3.4, 14, 4), ("Feb 2026", 92, 48, 63, 22, 3.6, 16, 4),
        ("Mar 2026", 98, 52, 66, 25, 3.9, 19, 4), ("Apr 2026", 99, 55, 68, 24, 4.1, 21, 4),
        ("May 2026", 103, 57, 69, 26, 4.3, 24, 4), ("Jun 2026", 106, 60, 72, 27, 4.6, 27, 4),
        ("Jul 2026", 108, 66, 72, 25, 5.0, 30, 4), ("Aug 2026", 110, 69, 74, 26, 5.3, 33, 4),
        ("Sep 2026", 117, 76, 81, 30, 5.9, 37, 4)]
for i, x in enumerate(data, 2):
    ws.append([x[0], x[1], x[2], x[3], x[4], f"=SUM(B{i}:E{i})", x[5], x[6], x[7]])
style_header(ws, len(hdr)); widths(ws, [11, 14, 18, 14, 11, 14, 18, 16, 14])
q = wb.create_sheet("Quarter summary")
q.append(["Measure", "Q3 2025", "Q3 2026", "Change"])
q.append(["Total requests", "=SUM('Monthly requests'!F2:F4)", "=SUM('Monthly requests'!F11:F13)", "=C2/B2-1"])
q.append(["Median turnaround, Sep (working days)", "='Monthly requests'!G4", "='Monthly requests'!G13", "=C3/B3-1"])
q.append(["Open requests at quarter end", "='Monthly requests'!H4", "='Monthly requests'!H13", "=C4/B4-1"])
q.append(["Analysts (FTE)", "='Monthly requests'!I4", "='Monthly requests'!I13", "=C5/B5-1"])
q.append(["Requests per analyst", "=B2/B5", "=C2/C5", "=C6/B6-1"])
for rr in range(2, 7): q[f"D{rr}"].number_format = "0%"
q["B6"].number_format = q["C6"].number_format = "0.0"
style_header(q, 4); widths(q, [38, 12, 12, 10])
dpt = wb.create_sheet("Q3 2026 by department")
dpt.append(["Department", "Requests", "Share"])
for i, (n, v) in enumerate([("Sales", 251), ("Finance", 198), ("Marketing", 176), ("Operations", 142), ("HR", 87)], 2):
    dpt.append([n, v, f"=B{i}/SUM($B$2:$B$6)"]); dpt[f"C{i}"].number_format = "0%"
dpt.append(["Total", "=SUM(B2:B6)", ""]); dpt["A7"].font = Font(name=ARIAL, bold=True)
style_header(dpt, 3); widths(dpt, [16, 11, 9])
for s in wb.worksheets:
    for row in s.iter_rows(min_row=2):
        for c in row:
            if not c.font.bold: c.font = BODY
wb.save(os.path.join(OUT, "Q3 requests data.xlsx"))

# ===================================================================== Ch 2.7 client budget workbook (with deliberate errors)
wb = Workbook(); a = wb.active; a.title = "Assumptions"
BLUE = Font(name=ARIAL, color="0000FF")
a.append(["Bramblewood Garden Centres – 2027 budget (prepared for Hartwell & Co)"]); a["A1"].font = Font(name=ARIAL, bold=True, size=13)
a.append([])
a.append(["Assumption", "Value", "Note"])
for rr in [("Sales growth 2027", 0.06, "Board target"), ("Price increase from Q2", 0.03, "Supplier costs rising"),
           ("Average staff cost per FTE (US$/quarter)", 9800, "Incl. payroll tax"),
           ("Cost of goods (% of sales)", 0.52, "2026 average")]:
    a.append(list(rr))
a["B4"].number_format = a["B5"].number_format = a["B7"].number_format = "0.0%"
a["B6"].number_format = '"$"#,##0'
for c in ["B4", "B5", "B6", "B7"]: a[c].font = BLUE
style_header(a, 3, row=3); a.freeze_panes = None
a.append([]); a.append(["Store codes"]); a["A9"].font = Font(name=ARIAL, bold=True)
a.append(["Code", "Store"])
for rr in [("BW-N", "Bramblewood North"), ("BW-E", "Bramblewood East"), ("BW-W", "Bramblewood West")]: a.append(list(rr))
widths(a, [42, 14, 26])

act = wb.create_sheet("Actuals 2026")
act.append(["Store", "Q1", "Q2", "Q3", "Q4 (est.)", "Year"])
for i, (s, *v) in enumerate([("Bramblewood North", 412000, 688000, 541000, 398000),
                             ("Bramblewood East", 305000, 512000, 420000, 301000),
                             ("Bramblewood West", 268000, 455000, 362000, 259000)], 2):
    act.append([s, *v, f"=SUM(B{i}:E{i})"])
act.append(["Total sales", "=SUM(B2:B4)", "=SUM(C2:C4)", "=SUM(D2:D4)", "=SUM(E2:E4)", "=SUM(F2:F4)"])
act.append(["Staff (FTE)", 38, 52, 46, 36, ""])
for row in act.iter_rows(min_row=2, max_row=5, min_col=2, max_col=6):
    for c in row: c.number_format = '"$"#,##0'
style_header(act, 6); widths(act, [20, 12, 12, 12, 12, 13])

f = wb.create_sheet("Forecast")
f.append(["2027 forecast", "Q1", "Q2", "Q3", "Q4", "Year"])
f.append(["Sales", "='Actuals 2026'!B5*(1+Assumptions!$B$4)",
          "='Actuals 2026'!C5*(1+Assumptions!$B$4)*(1+Assumptions!$B$5)",
          "='Actuals 2026'!D5*(1+Assumptions!$B$4)*(1+Assumptions!$B$5)",
          "='Actuals 2026'!E5*1.09", "=SUM(B2:E2)"])
f.append(["Cost of goods", "=B2*Assumptions!$B$7", "=C2*Assumptions!$B$7", "=D2*Assumptions!$B$7", "=E2*Assumptions!$B$7", "=SUM(B3:E3)"])
f.append(["Gross profit", "=B2-B3", "=C2-C3", "=D2-D3", "=E2-E3", "=SUM(B4:E4)"])
f.append(["Staff (FTE)", 39, 54, 48, None, ""])
f.append(["Staff cost", "=B5*Assumptions!$B$6", "=C5*Assumptions!$B$6", "=D5*Assumptions!$B$6", "=E5*Assumptions!$B$6", "=SUM(B6:E6)"])
f.append(["Operating profit", "=B4-B6", "=C4-C6", "=D4-D6", "=E4-E6", "=SUM(B7:E7)"])
f.append(["Sales per FTE", "=B2/B5", "=C2/C5", "=D2/D5", "=E2/E5", ""])
f.append(["Rent (all stores)", 96000, 96000, 96000, 96000, "=SUM(B9:E9)"])
f.append(["Net profit", "=B7-B9", "=C7-C9", "=D7-D9", "=E7-#REF!", "=SUM(B10:E10)"])
f.append([])
f.append(["Flagship store", "BW-C", "=VLOOKUP(B12,Assumptions!$A$11:$B$13,2,FALSE)"])
for row in f.iter_rows(min_row=2, max_row=10, min_col=2, max_col=6):
    for c in row:
        if c.row != 5: c.number_format = '"$"#,##0'
style_header(f, 6); widths(f, [20, 13, 13, 13, 13, 14])
for s in wb.worksheets:
    for row in s.iter_rows():
        for c in row:
            if c.font.color is None or c.font.color.rgb not in ("FF0000FF", "FFFFFFFF"):
                c.font = Font(name=ARIAL, bold=c.font.bold, size=c.font.size)
wb.save(os.path.join(OUT, "Client budget 2027.xlsx"))

# ===================================================================== Ch 2.9 Orders 2027 sheet
wb = Workbook(); ws = wb.active; ws.title = "Orders"
hdr = ["Date received", "Sender", "Customer name", "Event date", "Number of guests", "File name"]
ws.append(hdr); style_header(ws, len(hdr)); widths(ws, [15, 32, 24, 13, 17, 34])
rd = wb.create_sheet("Read me")
for line in ["How this sheet is used",
             "The Workspace Studio agent in Chapter 2.9 adds one row to the Orders tab for each catering order email.",
             "Leave the Orders tab empty apart from the header row, so you can see the agent's rows appear.",
             "Example of a row the agent should add:",
             "Date received: 2026-12-02 | Sender: grace.whitfield@example.com | Customer name: Grace Whitfield | Event date: 2027-01-23 | Number of guests: 35 | File name: Catering order form - Whitfield.pdf"]:
    rd.append([line])
rd["A1"].font = Font(name=ARIAL, bold=True, size=13)
for c in rd["A"][1:]: c.font = BODY
rd.column_dimensions["A"].width = 120
wb.save(os.path.join(OUT, "Orders 2027.xlsx"))

# ===================================================================== Ch 2.9 order emails + PDFs
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
FUNMI = "funmi@funmiskitchen.example"
orders = [
 ("Grace Whitfield", "grace.whitfield@example.com", "(614) 555-0121", "Baby shower", "Saturday, January 23, 2027", "1:00 p.m. – 4:00 p.m.",
  "Whitfield home, 88 Oak Terrace, Bexley, OH", 35, "Small Chops Reception", "Dessert table", "Two guests are vegan. No peanuts please.", "Whitfield"),
 ("Marcus Delgado (Linden Park Neighbors)", "events@lindenparkneighbors.example", "(614) 555-0124", "Winter community lunch",
  "Saturday, February 6, 2027", "12:00 p.m. – 2:30 p.m.", "Linden Park Community Center, Columbus, OH", 80, "Classic Buffet",
  "Beverage station", "Please include a vegetarian main. Setup from 11 a.m.", "Linden Park"),
 ("Dr. Helen Cho (Short North Dental)", "office@shortnorthdental.example", "(614) 555-0127", "Staff appreciation dinner",
  "Friday, January 15, 2027", "6:30 p.m. – 9:00 p.m.", "Short North Dental, 1100 N High St, Columbus, OH", 24,
  "West African Feast", "Celebration cake ('Thank you team!')", "One guest is gluten-free.", "Short North Dental"),
]
msgs = []
def order_pdf(o, path):
    c = canvas.Canvas(path, pagesize=letter); W, H = letter
    c.setFont("Helvetica-Bold", 18); c.drawString(72, H - 80, "Funmi's Kitchen – Catering order form")
    c.setFont("Helvetica", 10); c.drawString(72, H - 98, "Bakery & catering · Columbus, Ohio · funmiskitchen.example")
    y = H - 140
    for k, v in [("Customer name", o[0]), ("Email", o[1]), ("Phone", o[2]), ("Event", o[3]), ("Event date", o[4]),
                 ("Time", o[5]), ("Address", o[6]), ("Number of guests", str(o[7])), ("Menu", o[8]),
                 ("Add-ons", o[9]), ("Dietary needs / notes", o[10])]:
        c.setFont("Helvetica-Bold", 11); c.drawString(72, y, k)
        c.setFont("Helvetica", 11); c.drawString(230, y, v); y -= 24
    c.setFont("Helvetica-Oblique", 9)
    c.drawString(72, y - 20, "Sample order form for Google Gemini Visual Bible, Chapter 2.9. All details are fictional.")
    c.save()

def mkmsg(frm_name, frm, subject, sent, body, attach):
    m = EmailMessage()
    m["From"] = email.utils.formataddr((frm_name, frm)); m["To"] = email.utils.formataddr(("Funmi Adebayo", FUNMI))
    m["Subject"] = subject; m["Date"] = email.utils.format_datetime(sent)
    m["Message-ID"] = f"<{uuid.uuid4().hex[:16]}@samples.example>"
    m.set_content(body)
    if attach:
        with open(attach, "rb") as fh:
            m.add_attachment(fh.read(), maintype="application", subtype="pdf", filename=os.path.basename(attach))
    return m

base = os.path.join(OUT, "ch2.09-agent-test-emails")
for i, o in enumerate(orders, 1):
    pdf = os.path.join(base, f"Catering order form - {o[11]}.pdf"); order_pdf(o, pdf)
    m = mkmsg(o[0], o[1], f"Catering order – {o[3]}, {o[4].split(', ', 1)[1]}",
              dt.datetime(2026, 12, i, 9 + i, 15, tzinfo=ET),
              f"Hi Funmi,\n\nPlease find our catering order form attached for {o[7]} guests.\n"
              f"Let me know if you need anything else.\n\nThanks,\n{o[0].split(' (')[0]}\n{o[2]}\n", pdf)
    with open(os.path.join(base, f"0{i}-catering-order-{o[11].lower().replace(' ', '-')}.eml"), "wb") as fh:
        fh.write(bytes(m))
# decoys that must NOT start the agent
inv = os.path.join(base, "Invoice INV-2207 - Spring Valley Flour.pdf")
cv = canvas.Canvas(inv, pagesize=letter); cv.setFont("Helvetica-Bold", 18)
cv.drawString(72, 700, "Spring Valley Flour Co. – Invoice INV-2207"); cv.setFont("Helvetica", 11)
for k, line in enumerate(["Bill to: Funmi's Kitchen", "25 kg bread flour x 8 ........ $236.00",
                          "10 kg cake flour x 4 ......... $68.00", "Total due: $304.00 by December 18, 2026"]):
    cv.drawString(72, 660 - 22 * k, line)
cv.save()
for name, m in [("04-decoy-supplier-invoice.eml", mkmsg("Spring Valley Flour Co.", "billing@springvalleyflour.example",
                 "Invoice INV-2207 for your order", dt.datetime(2026, 12, 2, 8, 0, tzinfo=ET),
                 "Hello Funmi,\n\nYour invoice is attached. Payment is due by December 18, 2026.\n\nSpring Valley Flour Co.\n", inv)),
                ("05-decoy-catering-question-no-attachment.eml", mkmsg("Jo Martin", "jo.martin@example.net",
                 "Catering order question", dt.datetime(2026, 12, 3, 14, 40, tzinfo=ET),
                 "Hi Funmi, do you cater for 15 people? I haven't filled in the form yet. Thanks, Jo\n", None))]:
    with open(os.path.join(base, name), "wb") as fh: fh.write(bytes(m))

# Apps Script that SENDS the test orders from a second account
gs = r'''/**
 * Sends Funmi's three sample catering orders plus two decoys, for testing the
 * Workspace Studio agent in Chapter 2.9.
 *
 * Run this from a DIFFERENT Google account from the one that owns the agent,
 * so the emails arrive as new mail and the agent's starter fires.
 *  1. Set TO to the address of the account that runs the agent.
 *  2. Paste this file into a new project at https://script.google.com.
 *  3. Run sendAllTestEmails (or sendOneOrder to send just the first order).
 * The order forms are created as PDFs on the fly; you don't need to upload anything.
 */
const TO = 'funmi@your-workspace-domain.com';   // <-- change this

const ORDERS = [
  ['Grace Whitfield', 'Baby shower', 'Saturday, January 23, 2027', '1:00 p.m. – 4:00 p.m.', 'Whitfield home, 88 Oak Terrace, Bexley, OH', 35, 'Small Chops Reception', 'Dessert table', 'Two guests are vegan. No peanuts please.', 'Whitfield'],
  ['Marcus Delgado (Linden Park Neighbors)', 'Winter community lunch', 'Saturday, February 6, 2027', '12:00 p.m. – 2:30 p.m.', 'Linden Park Community Center, Columbus, OH', 80, 'Classic Buffet', 'Beverage station', 'Please include a vegetarian main. Setup from 11 a.m.', 'Linden Park'],
  ['Dr. Helen Cho (Short North Dental)', 'Staff appreciation dinner', 'Friday, January 15, 2027', '6:30 p.m. – 9:00 p.m.', 'Short North Dental, 1100 N High St, Columbus, OH', 24, 'West African Feast', "Celebration cake ('Thank you team!')", 'One guest is gluten-free.', 'Short North Dental']
];

function orderPdf_(o) {
  const rows = [['Customer name', o[0]], ['Event', o[1]], ['Event date', o[2]], ['Time', o[3]], ['Address', o[4]],
                ['Number of guests', o[5]], ['Menu', o[6]], ['Add-ons', o[7]], ['Dietary needs / notes', o[8]]]
    .map(r => '<tr><td style="font-weight:bold;padding:6px 18px 6px 0">' + r[0] + '</td><td>' + r[1] + '</td></tr>').join('');
  const html = '<h2>Funmi\'s Kitchen – Catering order form</h2><table style="font-family:Arial;font-size:12pt">' + rows +
               '</table><p style="font-size:9pt"><i>Sample order form. All details are fictional.</i></p>';
  return Utilities.newBlob(html, 'text/html', 'form.html').getAs('application/pdf')
                  .setName('Catering order form - ' + o[9] + '.pdf');
}

function sendOrder_(o) {
  const subject = 'Catering order – ' + o[1] + ', ' + o[2].split(', ').slice(1).join(', ');
  const body = 'Hi Funmi,\n\nPlease find our catering order form attached for ' + o[5] +
               ' guests.\nLet me know if you need anything else.\n\nThanks,\n' + o[0].split(' (')[0];
  GmailApp.sendEmail(TO, subject, body, { name: o[0], attachments: [orderPdf_(o)] });
}

function sendOneOrder() { sendOrder_(ORDERS[0]); }

function sendAllTestEmails() {
  ORDERS.forEach(sendOrder_);
  // Decoy 1: an attachment but not a catering order. The agent must NOT run.
  const inv = Utilities.newBlob('<h2>Spring Valley Flour Co. – Invoice INV-2207</h2><p>Total due: $304.00 by December 18, 2026</p>',
                                'text/html', 'inv.html').getAs('application/pdf').setName('Invoice INV-2207 - Spring Valley Flour.pdf');
  GmailApp.sendEmail(TO, 'Invoice INV-2207 for your order', 'Hello Funmi,\n\nYour invoice is attached.\n\nSpring Valley Flour Co.',
                     { name: 'Spring Valley Flour Co.', attachments: [inv] });
  // Decoy 2: the right words in the subject but no attachment.
  GmailApp.sendEmail(TO, 'Catering order question', 'Hi Funmi, do you cater for 15 people? I haven\'t filled in the form yet. Thanks, Jo',
                     { name: 'Jo Martin' });
}
'''
with open(os.path.join(base, "send-test-orders.gs"), "w") as fh: fh.write(gs)

# ===================================================================== Ch 2.10 original cartoon cat (reference character)
svg = '''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="1200" viewBox="0 0 1200 1200">
<rect width="1200" height="1200" fill="#FBF3E4"/>
<ellipse cx="600" cy="1050" rx="330" ry="40" fill="#E8DCC4"/>
<!-- tail with white tip -->
<path d="M820 900 C 1010 860, 1040 650, 930 560" stroke="#5B6B7A" stroke-width="58" fill="none" stroke-linecap="round"/>
<circle cx="930" cy="560" r="31" fill="#FFFFFF"/>
<!-- body -->
<ellipse cx="600" cy="820" rx="250" ry="230" fill="#5B6B7A"/>
<ellipse cx="600" cy="860" rx="140" ry="160" fill="#FFFFFF"/>
<!-- white socks -->
<ellipse cx="500" cy="1030" rx="70" ry="38" fill="#FFFFFF" stroke="#3E4A55" stroke-width="6"/>
<ellipse cx="700" cy="1030" rx="70" ry="38" fill="#FFFFFF" stroke="#3E4A55" stroke-width="6"/>
<!-- head -->
<polygon points="400,330 440,120 560,270" fill="#5B6B7A"/>
<polygon points="800,330 760,120 640,270" fill="#2F3A44"/>
<polygon points="430,300 455,175 530,275" fill="#F2B8B0"/>
<circle cx="600" cy="430" r="230" fill="#5B6B7A"/>
<!-- face patch -->
<ellipse cx="600" cy="510" rx="120" ry="90" fill="#FFFFFF"/>
<!-- eyes -->
<ellipse cx="515" cy="410" rx="38" ry="48" fill="#FFFFFF"/>
<ellipse cx="685" cy="410" rx="38" ry="48" fill="#FFFFFF"/>
<circle cx="522" cy="418" r="24" fill="#2B7A4B"/><circle cx="692" cy="418" r="24" fill="#2B7A4B"/>
<circle cx="526" cy="414" r="11" fill="#111"/><circle cx="696" cy="414" r="11" fill="#111"/>
<circle cx="531" cy="406" r="5" fill="#FFF"/><circle cx="701" cy="406" r="5" fill="#FFF"/>
<!-- nose and mouth -->
<polygon points="585,485 615,485 600,505" fill="#E07A6E"/>
<path d="M600 505 Q 600 535 570 540 M600 505 Q 600 535 630 540" stroke="#3E4A55" stroke-width="6" fill="none" stroke-linecap="round"/>
<!-- whiskers -->
<g stroke="#3E4A55" stroke-width="5" stroke-linecap="round">
<line x1="470" y1="505" x2="350" y2="485"/><line x1="470" y1="525" x2="350" y2="535"/>
<line x1="730" y1="505" x2="850" y2="485"/><line x1="730" y1="525" x2="850" y2="535"/></g>
<!-- red baker's scarf with yellow spots -->
<path d="M410 610 Q 600 690 790 610 L 800 660 Q 600 750 400 660 Z" fill="#C8372D"/>
<path d="M700 670 L 760 820 L 690 800 Z" fill="#C8372D"/>
<circle cx="500" cy="660" r="10" fill="#F4C542"/><circle cx="600" cy="690" r="10" fill="#F4C542"/>
<circle cx="700" cy="660" r="10" fill="#F4C542"/><circle cx="728" cy="760" r="9" fill="#F4C542"/>
</svg>'''
svgp = os.path.join(OUT, "ch2.10-images", "pepper-the-cat-reference.svg")
with open(svgp, "w") as fh: fh.write(svg)
subprocess.run(["rsvg-convert", "-w", "1200", "-h", "1200", svgp, "-o",
                os.path.join(OUT, "ch2.10-images", "pepper-the-cat-reference.png")], check=True)
os.remove(svgp)

# ===================================================================== Ch 2.8 skills
video_skill = """---
name: video-brief
description: Turns notes from a client call into a video project brief. Use when I paste call notes or mention a new client video project.
---

# Video project brief

Write a brief with these sections, in this order:

1. Goal: what the video must achieve, in one sentence
2. Audience: who will watch it, and where
3. Length and format
4. Style and references
5. Deadline and budget
6. Open questions: anything missing from the notes

Use plain US English. Never invent a budget or deadline. If the notes don't give one, add it to Open questions.

Use the attached file "Example brief - Brightwater Library.md" as a model for length and tone.
"""
with open(os.path.join(OUT, "ch2.08-skills/video-brief/SKILL.md"), "w") as fh: fh.write(video_skill)
with open(os.path.join(OUT, "ch2.08-skills/video-brief/Example brief - Brightwater Library.md"), "w") as fh:
    fh.write("""# Video project brief: Brightwater Library

**Goal:** Encourage families to sign up for the library's free summer reading challenge.

**Audience:** Parents of children aged 5–11 in Brightwater, watching on the library's Facebook and Instagram pages and on the screen in the library lobby.

**Length and format:** 45 seconds, vertical (9:16) for social media, plus a 16:9 version for the lobby screen. Captions burned in.

**Style and references:** Bright and playful, real families in the library (signed releases needed), upbeat acoustic music. Similar energy to last year's "Story Time" clip, but shorter.

**Deadline and budget:** Final cut by May 20 for a June 1 launch. Budget US$3,500 including one half-day shoot.

**Open questions:**
- Who signs the photo releases for children on the day?
- Can we film in the children's section during opening hours?
- Does the library need a Spanish-language version?
""")
style_skill = """---
name: match-my-writing-style
description: Rewrites any text so it sounds like Marcus Bell. Use when I ask for something "in my style", or when drafting anything I'll send to a client.
---

# Match my writing style

Rewrite the text so it sounds like me:

- Short sentences. Most under 15 words.
- Friendly and direct, never salesy. No "excited to", "thrilled", or "leverage".
- Start emails with "Hi [first name]," and end with "Cheers, Marcus".
- Use contractions (I'll, we're, don't).
- Put any question I need answered on its own line, in bold.
- Prices in US dollars with no decimals, such as $3,500.
- Don't add exclamation marks unless the original has one.

Keep every fact, figure, and date exactly as it is. If something is unclear, ask rather than guess.
"""
with open(os.path.join(OUT, "ch2.08-skills/match-my-writing-style/SKILL.md"), "w") as fh: fh.write(style_skill)
with open(os.path.join(OUT, "ch2.08-skills/Marcus call notes - Harlow and Co video.txt"), "w") as fh:
    fh.write("""Call w/ Priya Shah, Harlow and Co (architects), Tue 24 Nov 2026, 20 min

- they want a short video for their careers page + LinkedIn
- show what it's like to work there: studio, team lunches, site visits
- audience = architecture grads + people 3-5 yrs into career
- Priya liked our Brightwater Library video, "that energy but more grown-up"
- length: "short", maybe 60-90 sec? also cutdowns for social?
- want real staff not actors. ~6 people happy to be filmed, need releases
- could film at the summer party in July (Funmi's Kitchen catering it!) but they'd like something live by spring
- budget: Priya to check with partners, "not huge"
- no music preference, "nothing cheesy"
- deadline: launch with spring hiring push - she'll confirm date
- do they want captions in Spanish? didn't ask
""")
for sk in ["video-brief", "match-my-writing-style"]:
    subprocess.run(["zip", "-qrj", os.path.join(OUT, "ch2.08-skills", f"{sk}.zip"),
                    os.path.join(OUT, "ch2.08-skills", sk)], check=True)

# ===================================================================== Ch 2.6 Meet role-play script
with open(os.path.join(OUT, "ch2.06-meeting", "Meet role-play script - weekly team meeting.md"), "w") as fh:
    fh.write("""# Role-play script: Insights team weekly meeting (about 8 minutes)

Use this script to stage a short Google Meet call so that **Take notes for me**, **Ask Gemini**, and the follow-up tasks in Chapter 2.6 have something realistic to work with. You need three people (or two people and one extra device):

- **Helen Park** – manager, hosts the call and turns on Take notes for me
- **Dana Novak** – analyst
- **Jordan Vang** – data analyst, joins about two minutes late

Read naturally. You don't need to be word-perfect, but keep the names, numbers, and dates, because the notes and Gemini's answers depend on them.

---

**Helen:** Morning, Dana. Before we start, I've turned on Gemini notes for this call. Is everyone OK with that? … Great. Jordan's running late from another call, so let's begin.

**Helen:** First item, the Q3 report. Senior managers have it, and I'm presenting it on December 3. The main ask is one extra analyst.

**Dana:** Do you need anything else from us for that?

**Helen:** Yes. Dana, could you draft a short job description for the analyst role? Nothing formal, one page.

**Dana:** Sure. When do you need it?

**Helen:** Let's say before the presentation.

**Helen:** Second item, the sales dashboard. It's meant to launch on November 30, but the data refresh is still failing overnight.

**Dana:** Maybe we should move the launch to January. December is busy for sales anyway.

**Helen:** Let's not decide that today. I want Jordan's view first.

*[Jordan joins now. Jordan opens Ask Gemini and types: "What have I missed? List any decisions and anything assigned to me." Screenshot the private panel.]*

**Jordan:** Sorry, everyone. I'm here.

**Helen:** No problem. Jordan, the dashboard refresh. Can you fix it?

**Jordan:** I think it's the new finance table. I can have a fix by November 19.

**Helen:** Good. Then we keep the November 30 launch date. That's agreed.

**Helen:** And one more decision: we're freezing new dashboard requests until December 1, so the team can catch up on the backlog. Thirty-seven requests are still open.

**Jordan:** Makes sense. Who's telling the sales team?

**Helen:** Good question. Someone needs to email them this week.

*[Nobody volunteers. This creates an action with no owner.]*

**Helen:** Last thing, Q4 forecasts are due on December 11. Jordan, you're leading those.

**Jordan:** OK. December 11.

**Dana:** Also, we should book a room for the January planning day.

**Helen:** Yes, someone should. Right, that's everything. Thanks, both.

*[During the call, Dana can type in Ask Gemini: "What did Helen say about the deadline?" or "What are the open questions so far?"]*

---

## What the notes should contain

Use this list to check Gemini's notes in Chapter 2.6:

**Decisions**
- Keep the sales dashboard launch on **November 30** (once Jordan's fix is in).
- Freeze new dashboard requests until **December 1**.

**Not a decision** (a suggestion only): Dana's "maybe we should move the launch to January".

**Actions**
| Action | Owner | Due |
|---|---|---|
| Fix the dashboard data refresh | Jordan | November 19 |
| Draft a one-page analyst job description | Dana | "before the presentation" (December 3) |
| Lead the Q4 forecasts | Jordan | December 11 |
| Email the sales team about the request freeze | **No owner** | This week (vague) |
| Book a room for the January planning day | **No owner** | **No date** |
""")
print("orders rows:", len(rows), "late planted:", late_planted)
