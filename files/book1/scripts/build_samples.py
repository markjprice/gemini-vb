#!/usr/bin/env python3
"""
Build the Book 1 sample data pack for Dana Novak's fictional Google account.

Usage:
    python3 build_samples.py --week-of 2026-11-30 --out Book1-Samples
    python3 build_samples.py --week-of 2026-12-07 --dana-email my.test.account@gmail.com

--week-of   The Monday of the week you will take screenshots. Every "this week",
            "on Friday", and "next week" date is worked out from it.
--chicago   The Friday the Chicago long weekend starts (default 2027-04-09).
--dana-email  The address of the demo Google account. Default dana.novak@example.com.
            (The Gmail loader script also swaps this for the signed-in account.)

Requires: Pillow, reportlab (pip install pillow reportlab --break-system-packages)
"""
import argparse, csv, datetime as dt, os, uuid, email.utils
from email.message import EmailMessage
from zoneinfo import ZoneInfo

ET = ZoneInfo("America/New_York")

p = argparse.ArgumentParser()
p.add_argument("--week-of", default="2026-11-30")
p.add_argument("--chicago", default="2027-04-09")
p.add_argument("--dana-email", default="dana.novak@example.com")
p.add_argument("--out", default="Book1-Samples")
a = p.parse_args()

MON = dt.date.fromisoformat(a.week_of)
assert MON.weekday() == 0, "--week-of must be a Monday"
CHI = dt.date.fromisoformat(a.chicago)
assert CHI.weekday() == 4, "--chicago must be a Friday"
DANA = a.dana_email
OUT = a.out

def d(offset):            # date relative to the shoot-week Monday
    return MON + dt.timedelta(days=offset)

def at(day, hh, mm=0, tz=ET):
    return dt.datetime(day.year, day.month, day.day, hh, mm, tzinfo=tz)

def long_date(x):         # "Friday, December 4, 2026"
    return f"{x:%A}, {x:%B} {x.day}, {x.year}"

def short_date(x):        # "Fri, Dec 4"
    return f"{x:%a}, {x:%b} {x.day}"

def t12(x):               # "3:05 p.m."
    h = x.hour % 12 or 12
    return f"{h}:{x.minute:02d} {'a.m.' if x.hour < 12 else 'p.m.'}"

for sub in ["emails", "calendar", "contacts", "images", "scripts"]:
    os.makedirs(os.path.join(OUT, sub), exist_ok=True)

# ---------------------------------------------------------------- people
P = {
    "dana":   ("Dana Novak", DANA),
    "tom":    ("Tom Novak", "tom.novak@example.com"),
    "ava":    ("Ava Novak", "ava.novak@example.edu"),
    "leo":    ("Leo Novak", "leo.novak@example.com"),
    "walt":   ("Walt Novak", "walt.novak@example.com"),
    "frank":  ("Frank Hale", "frank.hale@example.net"),
    "greg":   ("Greg Hale", "greg.hale@example.net"),
    "marta":  ("Marta Kowal", "marta.kowal@example.org"),
    "pete":   ("Pete Kowal", "pete.kowal@example.org"),
    "nadia":  ("Nadia Kowal", "nadia.kowal@example.org"),
    "funmi":  ("Funmi Adebayo", "funmi.adebayo@example.com"),
    "chidi":  ("Chidi Adebayo", "chidi.adebayo@example.com"),
    "samw":   ("Sam Patel", "sam.patel@example.com"),
    "samn":   ("Sam Reyes", "sam.reyes@example.net"),
    "greta":  ("Greta Lindqvist", "greta.lindqvist@example.com"),
}
def addr(k): n, e = P[k]; return email.utils.formataddr((n, e))

# ---------------------------------------------------------------- emails
emails = []   # (filename, EmailMessage)
msgids = {}

def mk(fname, frm, to, subject, sent, body, cc=None, reply_to_key=None,
       key=None, attach=None):
    m = EmailMessage()
    m["From"] = frm
    m["To"] = to
    if cc: m["Cc"] = cc
    m["Subject"] = subject
    m["Date"] = email.utils.format_datetime(sent)
    mid = f"<{uuid.uuid4().hex[:16]}.{fname.split('.')[0]}@samples.example>"
    m["Message-ID"] = mid
    if reply_to_key:
        root, parent = reply_to_key
        m["In-Reply-To"] = msgids[parent]
        refs = msgids[root] if root == parent else f"{msgids[root]} {msgids[parent]}"
        m["References"] = refs
    m.set_content(body)
    if attach:
        path, mime = attach
        with open(path, "rb") as f:
            maintype, subtype = mime.split("/")
            m.add_attachment(f.read(), maintype=maintype, subtype=subtype,
                             filename=os.path.basename(path))
    if key: msgids[key] = mid
    emails.append((fname, m))

FRI = d(4)
ava_dep, ava_arr = at(FRI, 12, 40), at(FRI, 14, 58)

# Ch 1.2 / 1.6 – Ava's flight, forwarded by Ava
mk("01-ava-flight-forward.eml", addr("ava"), addr("dana"),
   f"Fwd: Your trip confirmation – Boston to Columbus – {short_date(FRI)}",
   at(d(-10), 21, 14),
   f"""Hi Mom,

Here's my flight home! Can you or Dad pick me up? Love you. xx
Ava

---------- Forwarded message ---------
From: Lakeshore Airways <reservations@lakeshore-airways.example>
Subject: Your trip confirmation – Boston to Columbus

Thank you for booking with Lakeshore Airways.

Confirmation code: QX7R2M
Passenger: AVA NOVAK

Flight LK 2217
{long_date(FRI)}
Depart  Boston (BOS) Terminal B   {t12(ava_dep)}
Arrive  Columbus (CMH) Concourse B  {t12(ava_arr)}
Seat 14C  ·  Main Cabin  ·  1 checked bag included

Check in opens 24 hours before departure.
All times are local.
""")

# Ch 1.6 – Dana's own flight ("What time does your flight land?")
den_out, den_back = d(14), d(16)
mk("02-dana-denver-flight.eml",
   "Lakeshore Airways <reservations@lakeshore-airways.example>", addr("dana"),
   f"Your trip confirmation – Columbus to Denver – {short_date(den_out)}",
   at(d(-6), 10, 2),
   f"""Thank you for booking with Lakeshore Airways.

Confirmation code: HN4P8D
Passenger: DANA NOVAK

Outbound – Flight LK 1408
{long_date(den_out)}
Depart  Columbus (CMH)  7:10 a.m. (Eastern)
Arrive  Denver (DEN)    8:35 a.m. (Mountain)

Return – Flight LK 1415
{long_date(den_back)}
Depart  Denver (DEN)    5:20 p.m. (Mountain)
Arrive  Columbus (CMH)  10:25 p.m. (Eastern)

Seats 9A / 9A  ·  Main Cabin
All times are local to each airport.
""")

SAT = d(5)
# Ch 1.6 – restaurant reservation (card when calling; "What time is dinner on Saturday?")
mk("03-marigold-bistro-reservation.eml",
   "Marigold Bistro <reservations@marigold-bistro.example>", addr("dana"),
   f"Reservation confirmed – Marigold Bistro, {short_date(SAT)} at 7:30 p.m.",
   at(d(-3), 16, 45),
   f"""Hi Dana,

Your table is confirmed.

Marigold Bistro
{long_date(SAT)} at 7:30 p.m.
Party of 4
Name on reservation: Novak
Reference: MB-55120

Phone: (614) 555-0142
Need to change your plans? Reply to this email or call us at least
24 hours ahead.

See you soon!
""")

# Ch 1.7 – washing machine receipt (PDF attached) and warranty registration
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
rpath = os.path.join(OUT, "images", "riverside-appliance-receipt.pdf")
c = canvas.Canvas(rpath, pagesize=letter)
W, H = letter
c.setFont("Helvetica-Bold", 20); c.drawString(72, H-80, "Riverside Appliance Co.")
c.setFont("Helvetica", 10)
c.drawString(72, H-98, "2280 Riverside Commons Blvd, Columbus, OH  ·  (614) 555-0177  ·  riverside-appliance.example")
c.setFont("Helvetica-Bold", 14); c.drawString(72, H-140, "SALES RECEIPT")
c.setFont("Helvetica", 11)
rows = [("Receipt no.", "RA-2025-031487"), ("Date of purchase", "March 14, 2025"),
        ("Customer", "Dana Novak"), ("Payment", "Visa ending 4417")]
y = H-165
for k, v in rows: c.drawString(72, y, k); c.drawString(220, y, v); y -= 18
y -= 14; c.line(72, y, W-72, y); y -= 20
c.setFont("Helvetica-Bold", 11)
c.drawString(72, y, "Item"); c.drawRightString(W-72, y, "Amount"); y -= 20
c.setFont("Helvetica", 11)
items = [("Tidewell TW-4500 front-load washer, 4.5 cu ft, white", "$849.99"),
         ("Delivery and installation", "$79.00"),
         ("Stainless steel inlet hoses (pair)", "$24.99"),
         ("Haul-away of old washer", "$25.00")]
for k, v in items: c.drawString(72, y, k); c.drawRightString(W-72, y, v); y -= 18
y -= 8; c.line(72, y, W-72, y); y -= 20
for k, v in [("Subtotal", "$978.98"), ("Sales tax (7.5%)", "$73.42")]:
    c.drawString(330, y, k); c.drawRightString(W-72, y, v); y -= 18
c.setFont("Helvetica-Bold", 12); c.drawString(330, y, "Total"); c.drawRightString(W-72, y, "$1,052.40")
y -= 40; c.setFont("Helvetica", 10)
c.drawString(72, y, "Manufacturer's warranty: 2 years parts and labor from date of purchase.")
c.drawString(72, y-14, "Register your appliance at tidewell.example/register. Keep this receipt as proof of purchase.")
c.save()

mk("04-washing-machine-receipt.eml",
   "Riverside Appliance Co. <receipts@riverside-appliance.example>", addr("dana"),
   "Your receipt from Riverside Appliance Co. (RA-2025-031487)",
   dt.datetime(2025, 3, 14, 15, 22, tzinfo=ET),
   """Hi Dana,

Thanks for shopping with Riverside Appliance Co. Your receipt is attached.

Order: Tidewell TW-4500 front-load washer
Purchase date: March 14, 2025
Delivery and installation: Tuesday, March 18, 2025, between 8 a.m. and noon

Your washer includes a 2-year manufacturer's warranty. Register it at
tidewell.example/register so you don't lose your proof of purchase.

Riverside Appliance Co.
(614) 555-0177
""", attach=(rpath, "application/pdf"))

mk("05-washer-warranty-registration.eml",
   "Tidewell Home Appliances <noreply@tidewell.example>", addr("dana"),
   "Your Tidewell product registration is complete",
   dt.datetime(2025, 3, 19, 9, 5, tzinfo=ET),
   """Hello Dana,

Thank you for registering your Tidewell appliance.

Product: TW-4500 front-load washer
Serial number: TW45-0325-118842
Purchase date: March 14, 2025
Retailer: Riverside Appliance Co.

Limited warranty: 2 years parts and labor
Warranty end date: March 14, 2027

Need service? Visit tidewell.example/service or call (800) 555-0136.
""")

# Ch 1.7 intro – the plumber who fixed the water heater
mk("06-plumber-water-heater-invoice.eml",
   "Brennan Plumbing & Heating <office@brennan-plumbing.example>", addr("dana"),
   "Invoice 24-0917 – water heater repair",
   dt.datetime(2024, 8, 21, 17, 40, tzinfo=ET),
   """Hi Dana,

Thanks for calling us out today. Mike replaced the thermostat and the lower
heating element on your 50-gallon electric water heater and flushed the tank.

Technician: Mike Brennan
Parts: thermostat, 4500 W heating element
Labor: 1.5 hours
Total: $286.50 (paid, card ending 4417)

Parts are guaranteed for 12 months. Call Mike directly on (614) 555-0158
if you have any problems.

Brennan Plumbing & Heating
""")

# Ch 1.7 – "Summer reunion" thread (7 messages)
reunion_to = ", ".join(addr(k) for k in ["dana", "greg", "pete", "nadia"])
mk("07-reunion-1.eml", addr("marta"), reunion_to, "Summer reunion",
   at(d(-12), 19, 3),
   """Hi everyone,

It's been three years, so let's do the Kowal–Hale summer reunion again!

When: Saturday, July 17 and Sunday, July 18, 2027
Where: Lake Hope State Park, shelter house by the beach

Here's who I'm hoping can help:
- Me: reserve the shelter house and two cabins by January 15
- Pete: grill and bring the propane, like last time
- Greg: order the family T-shirts. Sizes needed by March 1
- Dana: collect RSVPs from the Novak and Hale side by February 1
- Nadia: lawn games for the kids

Shout if any of that doesn't work.
Marta
""", key="r1")
mk("08-reunion-2.eml", addr("pete"), f"{addr('marta')}, {reunion_to}",
   "Re: Summer reunion", at(d(-11), 8, 15),
   """Count me in for the grill. I'll bring the big one this time.
Marta, can you check whether the shelter house has electricity? I want to
bring the slow cooker.

Pete
""", reply_to_key=("r1", "r1"), key="r2")
mk("09-reunion-3.eml", addr("greg"), f"{addr('marta')}, {reunion_to}",
   "Re: Summer reunion", at(d(-10), 12, 30),
   """T-shirts are fine. I'll send a sizes form after New Year. Everyone needs to
reply to it by March 1 or you get an XL.

Dana, can you also start a shared photo album so we're not texting 400
photos around afterwards?

Greg
""", reply_to_key=("r1", "r2"), key="r3")
mk("10-reunion-4.eml", addr("dana"), f"{addr('marta')}, " + ", ".join(addr(k) for k in ["greg", "pete", "nadia"]),
   "Re: Summer reunion", at(d(-9), 21, 40),
   """Happy to do RSVPs for our side. Greg, yes, I'll set up the photo album
closer to the date.

Dana
""", reply_to_key=("r1", "r3"), key="r4")
mk("11-reunion-5.eml", addr("nadia"), f"{addr('marta')}, {reunion_to}",
   "Re: Summer reunion", at(d(-6), 18, 2),
   """Lawn games are sorted – cornhole, giant Jenga, and a water balloon toss.
I'll need a hand carrying it all from the parking lot, so volunteers welcome.

Also: Grandma Irena turns 90 that weekend!! Can we do a cake on Saturday
evening? I'll organize a card for everyone to sign.

Nadia
""", reply_to_key=("r1", "r4"), key="r5")
mk("12-reunion-6.eml", addr("marta"), reunion_to, "Re: Summer reunion",
   at(d(-4), 7, 55),
   """Shelter house has power, Pete. Deposit is $75 – I'll pay it and we can
split it later.

Nadia, love the cake idea. Let's make Saturday evening the birthday dinner.
Pete will grill, so we just need sides and desserts.

Final ask for now: I need numbers for the cabins by February 1, so Dana,
please send me your side's RSVPs by then.
""", reply_to_key=("r1", "r5"), key="r6")
mk("13-reunion-7.eml", addr("marta"), addr("dana"), "Re: Summer reunion",
   at(d(-1), 20, 12),
   """Dana – quick one just for you. Can you, Tom, and the kids make both days,
or only Saturday? And could you bring a dessert for Grandma Irena's
birthday dinner on Saturday?

Thanks!
Marta
""", reply_to_key=("r1", "r6"), key="r7")

# Ch 1.9 – spring concert email
mk("14-lincoln-high-spring-concert.eml",
   "Lincoln High School Music Department <music@lincolnhigh.example>", addr("dana"),
   "Save the date: Spring Concert, Thursday, May 13",
   at(d(-2), 14, 10),
   """Dear Lincoln High families,

Please save the date for this year's Spring Concert, featuring the Concert
Band, Jazz Ensemble, and Choir.

Date: Thursday, May 13, 2027
Time: 7:00 p.m. (doors open at 6:30 p.m.)
Place: Lincoln High School Auditorium,
       1250 Maple Ridge Road, Columbus, OH 43221

Performers should arrive by 6:00 p.m. in concert black.
Tickets are free, but please reserve seats at lincolnhigh.example/concert.

Ms. R. Alvarez
Director of Music
""")

# Ch 1.11 – "Did I get an email from the school today?"  (loader inserts with today's date)
mk("today-lincoln-high-weekly-update.eml",
   "Lincoln High School <office@lincolnhigh.example>", addr("dana"),
   "Lincoln High weekly update", at(d(0), 7, 30),
   """Good morning, Lincoln High families,

- Picture retake day is next Wednesday. Order forms are in the front office.
- The library will close at 3 p.m. on Friday for staff training.
- Winter sports physical forms are due by the end of next week.

Have a great week,
Lincoln High School front office
(614) 555-0190
""")

# Ch 1.9 / 1.13 – renewals and bills
mk("15-car-insurance-renewal.eml",
   "Heartland Mutual Insurance <policyservice@heartland-mutual.example>", addr("dana"),
   "Your auto policy renews on June 15, 2027 – renew early and save",
   at(d(-5), 9, 30),
   """Hello Dana,

Your Heartland Mutual auto policy HM-AU-4471-0932 for your 2021 Subaru
Outback renews on June 15, 2027.

Renew online by June 15 to keep your cover without a break. Renew before
May 31 and we'll apply a 5% early-renewal discount.

Current six-month premium: $642.00

Heartland Mutual Insurance
(800) 555-0149
""")
mk("16-electric-bill.eml",
   "Buckeye Power & Light <billing@buckeye-power.example>", addr("dana"),
   f"Your {d(-1):%B} bill is ready", at(d(-1), 6, 0),
   f"""Hi Dana,

Your latest bill for account 7710-2234-09 is ready.

Amount due: $148.62
Due date: {long_date(d(10))}

Pay online at buckeye-power.example/pay or set up autopay to never miss a
due date.
""")
mk("17-streaming-renewal.eml",
   "Cinewave <membership@cinewave.example>", addr("dana"),
   "Your annual Cinewave membership renews soon", at(d(-2), 11, 0),
   f"""Hi Dana,

Just a heads-up: your Cinewave Family plan renews automatically on
{long_date(d(8))} for $129.99 a year.

No action is needed to keep watching. To change or cancel your plan, go to
Account > Membership before the renewal date.
""")

# Ch 1.9 – time zones: webinar in Pacific Time
mk("18-webinar-invitation-pacific.eml",
   "BrightHome Coalition <events@brighthome.example>", addr("dana"),
   "You're registered: Cut Your Winter Energy Bills (live webinar)",
   at(d(-3), 13, 20),
   f"""Hi Dana,

You're registered for our free live webinar.

Cut Your Winter Energy Bills
{long_date(d(8))}
4:00 p.m. – 5:00 p.m. Pacific Time (PT)

Join link: https://brighthome.example/live/winter-energy
Passcode: 482913

BrightHome Coalition, Sacramento, California
""")

# Ch 1.2 / 1.9 – "When is my dentist appointment?"
mk("19-dentist-appointment.eml",
   "Maple Grove Dental <appointments@maplegrovedental.example>", addr("dana"),
   "Appointment confirmation – Maple Grove Dental", at(d(-8), 12, 5),
   f"""Hi Dana,

This confirms your appointment:

Check-up and cleaning with Dr. Imani Brooks
{long_date(d(15))} at 10:30 a.m.

Maple Grove Dental, 455 Maple Grove Ave, Suite 200, Columbus, OH
(614) 555-0163

Please arrive 10 minutes early. To reschedule, give us 24 hours' notice.
""")

# Ch 1.10 – Chicago long weekend (Fri–Mon)
chi_sat, chi_sun, chi_mon = CHI + dt.timedelta(1), CHI + dt.timedelta(2), CHI + dt.timedelta(3)
mk("20-chicago-hotel.eml",
   "Wolf Point River Inn <stay@wolfpoint-river-inn.example>", addr("dana"),
   f"Booking confirmed: Wolf Point River Inn, {short_date(CHI)} – {short_date(chi_mon)}",
   at(d(-20), 20, 44),
   f"""Hi Dana,

Your stay is confirmed.

Wolf Point River Inn (fictional sample hotel)
Confirmation number: WPR-8830417

Check-in:  {long_date(CHI)}, from 4:00 p.m.
Check-out: {long_date(chi_mon)}, by 11:00 a.m.
Room: River View King, 2 adults
Rate: $229 per night x 3 nights (taxes and fees extra)
Parking: self-parking $45 per night, pay at the hotel

Free cancellation until 48 hours before check-in.
""")
mk("21-chicago-dinner-reservation.eml",
   "Prairie & Pine <reservations@prairie-and-pine.example>", addr("dana"),
   f"Your reservation at Prairie & Pine – {short_date(chi_sat)}",
   at(d(-19), 9, 12),
   f"""Hi Dana,

We look forward to welcoming you.

Prairie & Pine (fictional sample restaurant)
{long_date(chi_sat)} at 7:00 p.m.
Party of 2
Confirmation: PP-20417
""")
mk("22-chicago-architecture-cruise.eml",
   "Lakefront Architecture Cruises <tickets@lakefront-cruises.example>", addr("dana"),
   f"Your tickets: 90-minute river architecture cruise, {short_date(chi_sat)}",
   at(d(-19), 9, 40),
   f"""Hi Dana,

Your tickets are attached to this order.

Lakefront Architecture Cruises (fictional sample operator)
{long_date(chi_sat)}, boarding 10:45 a.m., departs 11:00 a.m.
2 adult tickets  ·  Order LAC-661094
Total: $96.00

Please arrive 15 minutes before departure.
""")

dana_e = DANA
for fname, m in emails:
    with open(os.path.join(OUT, "emails", fname), "wb") as f:
        f.write(bytes(m))

# ---------------------------------------------------------------- calendar
def ics_dt(x): return x.strftime("%Y%m%dT%H%M%S")
events = []
def ev(day, sh, sm, eh, em, title, loc="", desc="", attendees=()):
    events.append((at(day, sh, sm), at(day, eh, em), title, loc, desc, attendees))

ev(d(0), 18, 0, 19, 0, "Leo – soccer practice", "Berliner Sports Park, 325 Greenlawn Ave, Columbus, OH 43223")
ev(d(1), 9, 30, 10, 30, "Team stand-up", "Video call")
ev(d(1), 17, 30, 19, 30, "Leo – swim club", "Lincoln High School pool")
ev(d(2), 12, 0, 13, 0, "Lunch with Sam Reyes", "Columbus Metropolitan Library – Main Library, 96 S Grant Ave, Columbus, OH 43215")
ev(d(2), 19, 0, 20, 30, "Winter band concert – Lincoln High", "Lincoln High School Auditorium",
   "PRIVATE NOTES: Tom can't make it – work dinner. Bring $20 cash for the bake sale. "
   "Leo needs his black shirt ironed. Parking gate code 4417. "
   "Video link for Grandpa Walt: https://meet.example/lincoln-winter-concert",
   ("tom", "funmi"))
ev(d(3), 13, 0, 14, 30, "Client call – Hartley account", "Video call")
ev(d(3), 15, 0, 16, 0, "Haircut", "Studio 9")
ev(d(3), 18, 0, 20, 0, "Parent–teacher conferences", "Lincoln High School")
ev(d(4), 14, 0, 15, 30, "Quarterly review with Helen Park", "Office – Conference Room B")
ev(d(5), 9, 0, 10, 30, "Leo – soccer match", "Berliner Sports Park, 325 Greenlawn Ave, Columbus, OH 43223")
ev(d(5), 19, 30, 21, 30, "Dinner with Funmi & Chidi – Marigold Bistro", "Marigold Bistro",
   "Reservation MB-55120, table for 4", ("tom", "funmi", "chidi"))
ev(d(6), 11, 0, 12, 0, "Groceries and errands")
ev(d(8), 18, 30, 20, 0, "Book club", "Funmi's house")
ev(d(10), 7, 0, 8, 0, "Gym class")
ev(d(14), 7, 10, 8, 35, "Flight to Denver (LK 1408)", "John Glenn Columbus International Airport (CMH)",
   "Confirmation HN4P8D. Arrives 8:35 a.m. Mountain Time.")

lines = ["BEGIN:VCALENDAR", "VERSION:2.0", "PRODID:-//Gemini Visual Bible//Dana Novak samples//EN",
         "CALSCALE:GREGORIAN", "X-WR-CALNAME:Dana Novak (sample)", "X-WR-TIMEZONE:America/New_York",
         "BEGIN:VTIMEZONE", "TZID:America/New_York",
         "BEGIN:DAYLIGHT", "TZOFFSETFROM:-0500", "TZOFFSETTO:-0400", "TZNAME:EDT",
         "DTSTART:19700308T020000", "RRULE:FREQ=YEARLY;BYMONTH=3;BYDAY=2SU", "END:DAYLIGHT",
         "BEGIN:STANDARD", "TZOFFSETFROM:-0400", "TZOFFSETTO:-0500", "TZNAME:EST",
         "DTSTART:19701101T020000", "RRULE:FREQ=YEARLY;BYMONTH=11;BYDAY=1SU", "END:STANDARD",
         "END:VTIMEZONE"]
def esc(s): return s.replace("\\", "\\\\").replace(",", "\\,").replace(";", "\\;")
stamp = dt.datetime.now(dt.timezone.utc).strftime("%Y%m%dT%H%M%SZ")
for i, (s, e, title, loc, desc, att) in enumerate(events):
    lines += ["BEGIN:VEVENT", f"UID:dana-sample-{i:02d}-{s:%Y%m%d}@samples.example", f"DTSTAMP:{stamp}",
              f"DTSTART;TZID=America/New_York:{ics_dt(s)}", f"DTEND;TZID=America/New_York:{ics_dt(e)}",
              f"SUMMARY:{esc(title)}"]
    if loc: lines.append(f"LOCATION:{esc(loc)}")
    if desc: lines.append(f"DESCRIPTION:{esc(desc)}")
    for k in att:
        n, em_ = P[k]
        lines.append(f"ATTENDEE;CN={n};PARTSTAT=ACCEPTED:mailto:{em_}")
    lines.append("END:VEVENT")
lines.append("END:VCALENDAR")
with open(os.path.join(OUT, "calendar", "dana-novak-calendar.ics"), "w", newline="") as f:
    f.write("\r\n".join(lines) + "\r\n")

# ---------------------------------------------------------------- contacts
bday_soon = d(9)   # a birthday in the week after the shoot week (Ch 1.13)
hdr = ["First Name", "Last Name", "Nickname", "Organization Name", "Birthday", "Notes", "Labels",
       "E-mail 1 - Label", "E-mail 1 - Value", "Phone 1 - Label", "Phone 1 - Value",
       "Address 1 - Label", "Address 1 - Formatted", "Relation 1 - Label", "Relation 1 - Value"]
C = [
 ["Tom", "Novak", "", "", "1971-06-02", "Dana's husband", "Family", "Home", "tom.novak@example.com", "Mobile", "(614) 555-0101", "", "", "Spouse", "Dana Novak"],
 ["Ava", "Novak", "", "", "2006-09-21", "Daughter, at university in Boston", "Family", "Home", "ava.novak@example.edu", "Mobile", "(614) 555-0102", "", "", "Mother", "Dana Novak"],
 ["Leo", "Novak", "", "", "2011-02-11", "Son. Vegetarian. Plays soccer and swims.", "Family", "Home", "leo.novak@example.com", "Mobile", "(614) 555-0103", "", "", "Mother", "Dana Novak"],
 ["Walt", "Novak", "Grandpa Walt", "", "1952-06-12", "Tom's father. Lives with us.", "Family", "Home", "walt.novak@example.com", "Mobile", "(614) 555-0104", "", "", "", ""],
 ["Frank", "Hale", "Dad", "", "1948-11-12", "Dana's dad", "Family", "Home", "frank.hale@example.net", "Mobile", "(614) 555-0105", "", "", "", ""],
 ["Greg", "Hale", "", "", "1975-03-08", "Dana's brother", "Family", "Home", "greg.hale@example.net", "Mobile", "(614) 555-0106", "", "", "", ""],
 ["Marta", "Kowal", "", "", "1969-07-27", "Cousin. Organizing the summer reunion.", "Family", "Home", "marta.kowal@example.org", "Mobile", "(614) 555-0107", "", "", "", ""],
 ["Funmi", "Adebayo", "", "Funmi's Kitchen", f"1974-{bday_soon:%m-%d}", "Friend. Book club. Runs Funmi's Kitchen (bakery and catering).", "Friends", "Home", "funmi.adebayo@example.com", "Mobile", "(614) 555-0108", "", "", "", ""],
 ["Chidi", "Adebayo", "", "", "1972-01-19", "Funmi's husband", "Friends", "Home", "chidi.adebayo@example.com", "Mobile", "(614) 555-0109", "", "", "", ""],
 ["Sam", "Patel", "Sam (work)", "Hartwell & Co", "", "Colleague in the Insights team", "Work", "Work", "sam.patel@example.com", "Work", "(614) 555-0110", "", "", "", ""],
 ["Sam", "Reyes", "Sam (neighbor)", "", "", "Neighbor at number 14", "Friends", "Home", "sam.reyes@example.net", "Mobile", "(614) 555-0111", "", "", "", ""],
 ["Helen", "Park", "Helen (boss)", "Hartwell & Co", "", "Dana's manager, Insights team", "Work", "Work", "helen.park@example.com", "Work", "(614) 555-0113", "", "", "", ""],
 ["Jordan", "Vang", "", "Hartwell & Co", "", "Data analyst, Insights team", "Work", "Work", "jordan.vang@example.com", "Work", "(614) 555-0114", "", "", "", ""],
 ["Greta", "Lindqvist", "Babysitter", "", "", "Babysitter. Available weekday evenings.", "", "Home", "greta.lindqvist@example.com", "Mobile", "(614) 555-0112", "", "", "", ""],
 ["Mike", "Brennan", "Plumber", "Brennan Plumbing & Heating", "", "Fixed the water heater in Aug 2024", "", "Work", "office@brennan-plumbing.example", "Mobile", "(614) 555-0158", "", "", "", ""],
 ["", "", "", "Northside Animal Clinic", "", "Vet for Biscuit (dog)", "", "Work", "front-desk@northside-vet.example", "Work", "(614) 555-0171", "", "", "", ""],
 ["", "", "", "Maple Grove Dental", "", "Dr. Imani Brooks", "", "Work", "appointments@maplegrovedental.example", "Work", "(614) 555-0163", "Work", "455 Maple Grove Ave, Suite 200, Columbus, OH", "", ""],
 ["", "", "", "Lincoln High School", "", "Leo's school – front office", "", "Work", "office@lincolnhigh.example", "Work", "(614) 555-0190", "", "", "", ""],
]
with open(os.path.join(OUT, "contacts", "dana-novak-contacts.csv"), "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f); w.writerow(hdr); w.writerows(C)

# ---------------------------------------------------------------- poster (Ch 1.9)
from PIL import Image, ImageDraw, ImageFont
F = "/usr/share/fonts/truetype/dejavu/"
def font(n, s): return ImageFont.truetype(F + n, s)
im = Image.new("RGB", (1600, 2400), (250, 246, 236))
g = ImageDraw.Draw(im)
g.rectangle([40, 40, 1560, 2360], outline=(40, 60, 30), width=14)
g.rectangle([40, 40, 1560, 560], fill=(46, 84, 44))
def ctr(y, text, fnt, fill):
    w = g.textlength(text, font=fnt); g.text(((1600 - w) / 2, y), text, font=fnt, fill=fill)
ctr(110, "MAPLE RIDGE", font("DejaVuSerif-Bold.ttf", 150), (250, 246, 236))
ctr(290, "FARMERS' MARKET", font("DejaVuSerif-Bold.ttf", 120), (250, 246, 236))
ctr(450, "Fresh · Local · Seasonal", font("DejaVuSerif-Italic.ttf", 64), (230, 220, 180))
# simple produce motifs
for i, x in enumerate(range(190, 1400, 260)):
    cy = 760
    g.ellipse([x, cy - 90, x + 180, cy + 90], fill=[(200, 60, 50), (230, 150, 40), (90, 140, 60), (150, 50, 90), (220, 190, 60)][i], outline=(40, 40, 30), width=6)
    g.line([x + 90, cy - 90, x + 110, cy - 140], fill=(60, 90, 40), width=10)
ctr(960, "EVERY SATURDAY IN JUNE", font("DejaVuSans-Bold.ttf", 92), (30, 30, 30))
ctr(1100, "June 5 · 12 · 19 · 26, 2027", font("DejaVuSans.ttf", 80), (30, 30, 30))
ctr(1240, "8 a.m. – 12 noon", font("DejaVuSans-Bold.ttf", 120), (46, 84, 44))
g.line([200, 1430, 1400, 1430], fill=(46, 84, 44), width=6)
ctr(1480, "Maple Ridge Park, South Lawn", font("DejaVuSans-Bold.ttf", 72), (30, 30, 30))
ctr(1580, "400 Maple Ridge Road, Columbus, OH", font("DejaVuSans.ttf", 60), (30, 30, 30))
for k, line in enumerate(["Over 40 local farms and makers",
                          "Live music from 10 a.m. · Kids' craft tent",
                          "Free parking on Elm Street · Leashed dogs welcome"]):
    ctr(1740 + k * 90, line, font("DejaVuSans.ttf", 56), (60, 60, 60))
ctr(2120, "maple-ridge-market.example", font("DejaVuSansMono.ttf", 54), (46, 84, 44))
ctr(2210, "Rain or shine", font("DejaVuSerif-Italic.ttf", 54), (60, 60, 60))
im.save(os.path.join(OUT, "images", "farmers-market-poster.png"))

# ---------------------------------------------------------------- Gmail loader (Apps Script)
gs = r'''/**
 * Loads the sample .eml files into the Gmail inbox of the account that runs it.
 *
 * Setup (about 3 minutes):
 *  1. Sign in to the DEMO Google account (not your own).
 *  2. In Google Drive, create a folder called  Dana-sample-emails  and upload
 *     every file from the emails folder of the sample pack into it.
 *  3. Go to https://script.google.com, create a new project, and paste this file.
 *  4. Click Services (+), add "Gmail API", and click Add.
 *  5. Select loadSampleEmails and click Run. Approve the permissions.
 *
 * Messages keep their original dates (Date header), except files whose names
 * start with "today-", which arrive with today's date. Messages that Dana
 * wrote are filed under Sent. Thread replies are grouped into one thread.
 * Run it once only; running it again creates duplicates.
 */
const FOLDER_NAME = 'Dana-sample-emails';
const PLACEHOLDER = '__DANA_EMAIL__';

function loadSampleEmails() {
  const me = Session.getActiveUser().getEmail();
  const it = DriveApp.getFoldersByName(FOLDER_NAME);
  if (!it.hasNext()) throw new Error('Folder not found: ' + FOLDER_NAME);
  const folder = it.next();
  const files = [];
  const fit = folder.getFiles();
  while (fit.hasNext()) {
    const f = fit.next();
    if (f.getName().toLowerCase().endsWith('.eml')) files.push(f);
  }
  files.sort((a, b) => a.getName().localeCompare(b.getName()));

  const threadByMsgId = {};
  files.forEach(f => {
    let text = f.getBlob().getDataAsString('UTF-8').split(PLACEHOLDER).join(me);
    const header = text.split(/\r?\n\r?\n/)[0];
    const get = name => {
      const m = header.match(new RegExp('^' + name + ':\\s*(.+)$', 'mi'));
      return m ? m[1].trim() : '';
    };
    const fromMe = get('From').toLowerCase().indexOf(me.toLowerCase()) >= 0;
    const resource = {
      raw: Utilities.base64EncodeWebSafe(Utilities.newBlob(text).getBytes()),
      labelIds: fromMe ? ['SENT'] : ['INBOX', 'UNREAD']
    };
    const refs = get('References');
    if (refs) {
      const root = refs.split(/\s+/)[0];
      if (threadByMsgId[root]) resource.threadId = threadByMsgId[root];
    }
    const opts = { internalDateSource: f.getName().indexOf('today-') === 0 ? 'receivedTime' : 'dateHeader' };
    const res = Gmail.Users.Messages.insert(resource, 'me', null, opts);
    threadByMsgId[get('Message-ID')] = res.threadId;
    Logger.log('Inserted ' + f.getName());
  });
}
'''
with open(os.path.join(OUT, "scripts", "load-sample-emails.gs"), "w") as f:
    f.write(gs)

# The loader swaps a placeholder for the signed-in address; write the placeholder
# into the .eml copies only when the default example address is used.
if DANA == "dana.novak@example.com":
    for fname, _ in emails:
        path = os.path.join(OUT, "emails", fname)
        with open(path, "rb") as f: b = f.read()
        with open(path, "wb") as f: f.write(b.replace(DANA.encode(), b"__DANA_EMAIL__"))

print(f"Built {len(emails)} emails, {len(events)} events, {len(C)} contacts in {OUT}/")
print(f"Shoot week: {MON} to {d(6)}  ·  Ava lands {long_date(FRI)} {t12(ava_arr)}  ·  Chicago {CHI} to {chi_mon}")
