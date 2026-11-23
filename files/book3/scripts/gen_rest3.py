#!/usr/bin/env python3
"""Book 3: class sleep survey, French vocabulary notebook, professor's reading-list email, loader script."""
import os, random, math, datetime as dt, email.utils
from email.message import EmailMessage
from zoneinfo import ZoneInfo
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.utils import get_column_letter

OUT = "Book3-Samples"; ET = ZoneInfo("America/New_York")
A = "Arial"; HF = Font(name=A, bold=True, color="FFFFFF"); FILL = PatternFill("solid", fgColor="1F4E79"); BODY = Font(name=A)
def header(ws, n, row=1):
    for c in range(1, n + 1):
        x = ws.cell(row, c); x.font, x.fill = HF, FILL; x.alignment = Alignment(wrap_text=True, vertical="center")
    ws.freeze_panes = ws.cell(row + 1, 1)
def widths(ws, w):
    for i, v in enumerate(w, 1): ws.column_dimensions[get_column_letter(i)].width = v

# ------------------------------------------------------------- class sleep survey (Ch 3.5)
random.seed(306)
rows = []
for i in range(1, 49):
    sleep = round(min(9.5, max(4.5, random.gauss(6.9, 1.0))), 1)
    consistency = random.choice(["Very regular", "Mostly regular", "Mostly regular", "Irregular", "Very irregular"])
    caffeine = max(0, round(random.gauss(2.0, 1.3)))
    screen = round(max(0, random.gauss(55, 25)) / 5) * 5
    noise = random.gauss(0, 3.0)
    bonus = {"Very regular": 0.8, "Mostly regular": 0.3, "Irregular": -0.3, "Very irregular": -0.8}[consistency]
    score = round(min(20, max(5, 9.5 + 1.0 * (sleep - 4.5) + bonus + noise)))
    rows.append([f"S{i:02d}", sleep, consistency, caffeine, screen, score])
xs = [r[1] for r in rows]; ys = [r[5] for r in rows]
mx, my = sum(xs) / len(xs), sum(ys) / len(ys)
r = sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / math.sqrt(sum((x - mx) ** 2 for x in xs) * sum((y - my) ** 2 for y in ys))
slope = sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / sum((x - mx) ** 2 for x in xs)
wb = Workbook(); ws = wb.active; ws.title = "Survey responses"
hdr = ["Student ID", "Average sleep last week (hours per night)", "Sleep schedule", "Caffeinated drinks per day",
       "Screen time after 10 p.m. (minutes)", "Quiz 3 score (out of 20)"]
ws.append(hdr)
for rr in rows: ws.append(rr)
header(ws, len(hdr)); widths(ws, [11, 20, 16, 14, 18, 14])
for row in ws.iter_rows(min_row=2):
    for c in row: c.font = BODY
ab = wb.create_sheet("About this survey")
for line in ["PSY201 class sleep survey (fictional sample data)",
             "Anonymous survey of 48 students in PSY201, completed the week of October 12, 2026, after Quiz 3.",
             "Students reported their average sleep over the previous 7 nights, how regular their sleep schedule was,",
             "caffeinated drinks per day, and minutes of screen time after 10 p.m. Quiz 3 scores were added by the course team.",
             "Self-reported data. Correlational only. Generated for Google Gemini Visual Bible; not real students."]:
    ab.append([line])
ab["A1"].font = Font(name=A, bold=True, size=13)
for c in ab["A"][1:]: c.font = BODY
ab.column_dimensions["A"].width = 110
wb.save(os.path.join(OUT, "PSY201 class sleep survey.xlsx"))

# ------------------------------------------------------------- French vocabulary notebook (Ch 3.10)
wb = Workbook(); ws = wb.active; ws.title = "Vocabulary"
hdr = ["Date", "French", "English", "Example sentence", "Situation", "Known? (Y/N)"]
ws.append(hdr)
for rr in [("2026-11-16", "Enchantée", "Nice to meet you (said by a woman)", "Bonjour, je suis Ava. Enchantée !", "Airport", "Y"),
           ("2026-11-16", "le vol", "the flight", "Mon vol était un peu long.", "Airport", "Y"),
           ("2026-11-16", "fatigué(e)", "tired", "Je suis un peu fatiguée.", "Airport", "N"),
           ("2026-11-18", "je voudrais", "I would like", "Je voudrais un café, s'il vous plaît.", "Café", "Y"),
           ("2026-11-18", "pour emporter", "to go / takeaway", "Un muffin pour emporter, s'il vous plaît.", "Café", "N"),
           ("2026-11-20", "un dépanneur", "a convenience store (Quebec)", "Il y a un dépanneur au coin de la rue.", "Shopping", "N"),
           ("2026-11-20", "le souper", "dinner (Quebec)", "On soupe à six heures.", "Host family", "N")]:
    ws.append(list(rr))
header(ws, len(hdr)); widths(ws, [12, 18, 30, 42, 14, 12])
for row in ws.iter_rows(min_row=2):
    for c in row: c.font = BODY
rd = wb.create_sheet("How to use")
for line in ["Ava's French vocabulary notebook (sample)",
             "After each Gemini Live practice, ask: \"Make a table of the new words and phrases from this conversation, with the French, the English, and an example sentence for each.\"",
             "Paste the new rows into the Vocabulary tab. Once a week, add this sheet to a notebook in Gemini Notebook and ask for flashcards (Chapter 3.7).",
             "The rows already in the Vocabulary tab are examples. Keep them or delete them."]:
    rd.append([line])
rd["A1"].font = Font(name=A, bold=True, size=13)
for c in rd["A"][1:]: c.font = BODY
rd.column_dimensions["A"].width = 120
os.makedirs(os.path.join(OUT, "ch3.10-french"), exist_ok=True)
wb.save(os.path.join(OUT, "ch3.10-french", "French vocabulary notebook.xlsx"))

# ------------------------------------------------------------- Professor's reading list email (Ch 3.3)
os.makedirs(os.path.join(OUT, "ch3.03-gmail"), exist_ok=True)
m = EmailMessage()
m["From"] = email.utils.formataddr(("Prof. Rebecca Lindgren", "r.lindgren@baycolony.example.edu"))
m["To"] = email.utils.formataddr(("PSY201 students", "psy201-fall26@baycolony.example.edu"))
m["Bcc"] = "__ME__"
m["Subject"] = "PSY201 essay reading list: sleep and memory"
m["Date"] = email.utils.format_datetime(dt.datetime(2026, 10, 14, 21, 5, tzinfo=ET))
m["Message-ID"] = "<psy201-reading-list-2026@baycolony.example.edu>"
m.set_content("""Hi everyone,

As promised in today's lecture, here's the reading list for the essay
"Do students who sleep more remember more?" Start with the first two for
background, then use the others for evidence and debate.

Background and theory
1. Diekelmann, S., & Born, J. (2010). The memory function of sleep.
   Nature Reviews Neuroscience, 11(2), 114-126. https://doi.org/10.1038/nrn2762
2. Rasch, B., & Born, J. (2013). About sleep's role in memory.
   Physiological Reviews, 93, 681-766.

Evidence
3. Okano, K., Kaczmarzyk, J. R., Dave, N., Gabrieli, J. D. E., & Grossman, J. C. (2019).
   Sleep quality, duration, and consistency are associated with better academic
   performance in college students. npj Science of Learning, 4, 16.
   https://doi.org/10.1038/s41539-019-0055-z
4. Berres, S., & Erdfelder, E. (2021). The sleep benefit in episodic memory:
   An integrative review and a meta-analysis. Psychological Bulletin, 147(12),
   1309-1353. https://doi.org/10.1037/bul0000350

Debate
5. Cordi, M. J., & Rasch, B. (2021). How robust are sleep-mediated memory
   benefits? Current Opinion in Neurobiology.
6. Newbury, C. R., & Monaghan, P. (2019). When does sleep affect veridical
   and false memory consolidation? A meta-analysis. Psychonomic Bulletin &
   Review, 26, 387-400. https://doi.org/10.3758/s13423-018-1528-4

Essay due: Friday, December 11, by 5 p.m. 2,000 words, APA style.
Please read the sources yourself - don't cite anything you haven't opened.
Our course AI policy is on the syllabus (AI to learn and plan: yes;
AI-written text: no).

Office hours: Thursdays 2-4 p.m., room 214.

Best,
Prof. Lindgren
""")
with open(os.path.join(OUT, "ch3.03-gmail", "PSY201 reading list email.eml"), "wb") as fh:
    fh.write(bytes(m))
gs = r'''/**
 * Inserts the sample .eml files into the Gmail inbox of the account that runs it
 * (for example, a demo account for Ava Novak).
 *  1. In Google Drive, create a folder called  Book3-sample-emails  and upload the .eml files.
 *  2. Paste this file into a new project at https://script.google.com.
 *  3. Click Services (+), add "Gmail API", then run loadSampleEmails once.
 * Messages keep their original date. __ME__ is replaced with the signed-in address.
 */
const FOLDER_NAME = 'Book3-sample-emails';
function loadSampleEmails() {
  const me = Session.getActiveUser().getEmail();
  const files = DriveApp.getFoldersByName(FOLDER_NAME).next().getFiles();
  while (files.hasNext()) {
    const f = files.next();
    if (!f.getName().toLowerCase().endsWith('.eml')) continue;
    const text = f.getBlob().getDataAsString('UTF-8').split('__ME__').join(me);
    Gmail.Users.Messages.insert(
      { raw: Utilities.base64EncodeWebSafe(Utilities.newBlob(text).getBytes()), labelIds: ['INBOX', 'UNREAD'] },
      'me', null, { internalDateSource: 'dateHeader' });
    Logger.log('Inserted ' + f.getName());
  }
}
'''
with open(os.path.join(OUT, "ch3.03-gmail", "load-sample-emails.gs"), "w") as fh: fh.write(gs)
print(f"survey r = {r:.2f}, r2 = {r*r:.2f}, slope = {slope:.2f} points per hour, mean sleep {mx:.2f}, mean score {my:.1f}")
