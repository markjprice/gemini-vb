// Book 2 sample Word documents (docx-js)
const fs = require("fs");
const path = require("path");
const {
  Document, Packer, Paragraph, TextRun, HeadingLevel, Table, TableRow, TableCell, WidthType,
  ShadingType, AlignmentType, LevelFormat, Header, Footer, PageNumber, BorderStyle, TabStopType,
} = require("docx");

const OUT = "Book2-Samples";
const FONT = "Arial";
const W = 9360; // content width in DXA (8.5in - 2 x 1in)

const styles = {
  default: { document: { run: { font: FONT, size: 22 } } },
  paragraphStyles: [
    { id: "Title", name: "Title", basedOn: "Normal", next: "Normal",
      run: { font: FONT, size: 40, bold: true, color: "2E5430" }, paragraph: { spacing: { before: 0, after: 120 }, keepNext: true } },
    { id: "Heading1", name: "Heading 1", basedOn: "Normal", next: "Normal", quickFormat: true,
      run: { font: FONT, size: 30, bold: true, color: "2E5430" }, paragraph: { spacing: { before: 300, after: 120 }, keepNext: true, outlineLevel: 0 } },
    { id: "Heading2", name: "Heading 2", basedOn: "Normal", next: "Normal", quickFormat: true,
      run: { font: FONT, size: 24, bold: true, color: "333333" }, paragraph: { spacing: { before: 200, after: 80 }, keepNext: true, outlineLevel: 1 } },
  ],
};
const numbering = {
  config: [
    { reference: "bul", levels: [{ level: 0, format: LevelFormat.BULLET, text: "•", alignment: AlignmentType.LEFT,
      style: { paragraph: { indent: { left: 540, hanging: 270 } } } },
      { level: 1, format: LevelFormat.BULLET, text: "–", alignment: AlignmentType.LEFT,
      style: { paragraph: { indent: { left: 1000, hanging: 270 } } } }] },
    { reference: "num", levels: [{ level: 0, format: LevelFormat.DECIMAL, text: "%1.", alignment: AlignmentType.LEFT,
      style: { paragraph: { indent: { left: 540, hanging: 360 } } } },
      { level: 1, format: LevelFormat.LOWER_LETTER, text: "(%2)", alignment: AlignmentType.LEFT,
      style: { paragraph: { indent: { left: 1080, hanging: 400 } } } }] },
  ],
};

// --- helpers: strings may contain **bold** segments
function runs(text, opts = {}) {
  return text.split(/(\*\*[^*]+\*\*)/).filter(Boolean).map(s =>
    s.startsWith("**") ? new TextRun({ text: s.slice(2, -2), bold: true, ...opts }) : new TextRun({ text: s, ...opts }));
}
const T = t => new Paragraph({ style: "Title", children: runs(t) });
const H1 = t => new Paragraph({ heading: HeadingLevel.HEADING_1, children: runs(t) });
const H2 = t => new Paragraph({ heading: HeadingLevel.HEADING_2, children: runs(t) });
const P = (t, o = {}) => new Paragraph({ spacing: { after: 120 }, children: runs(t, o.run || {}), alignment: o.align });
const B = (t, lvl = 0) => new Paragraph({ numbering: { reference: "bul", level: lvl }, spacing: { after: 60 }, children: runs(t) });
let numInstance = 0;
function numbered(items) { // items: string or [string, [sub...]]
  numInstance++;
  const out = [];
  for (const it of items) {
    const [t, subs] = Array.isArray(it) ? it : [it, []];
    out.push(new Paragraph({ numbering: { reference: "num", level: 0, instance: numInstance }, spacing: { after: 80 }, children: runs(t) }));
    for (const s of subs) out.push(new Paragraph({ numbering: { reference: "num", level: 1, instance: numInstance }, spacing: { after: 60 }, children: runs(s) }));
  }
  return out;
}
const border = { style: BorderStyle.SINGLE, size: 4, color: "BFBFBF" };
function table(rows, widths, header = true) {
  return new Table({
    width: { size: widths.reduce((a, b) => a + b, 0), type: WidthType.DXA }, columnWidths: widths,
    rows: rows.map((r, i) => new TableRow({ tableHeader: header && i === 0,
      children: r.map((c, j) => new TableCell({
        width: { size: widths[j], type: WidthType.DXA },
        borders: { top: border, bottom: border, left: border, right: border },
        shading: header && i === 0 ? { fill: "2E5430", type: ShadingType.CLEAR, color: "auto" } : undefined,
        margins: { top: 60, bottom: 60, left: 100, right: 100 },
        children: String(c).split("\n").map(line => new Paragraph({ children: runs(line, header && i === 0 ? { bold: true, color: "FFFFFF" } : {}) })),
      })) })),
  });
}
const gap = () => new Paragraph({ children: [] });
function doc(children, { header, footer } = {}) {
  return new Document({
    styles, numbering,
    sections: [{
      properties: { page: { size: { width: 12240, height: 15840 }, margin: { top: 1440, bottom: 1440, left: 1440, right: 1440 } } },
      headers: header ? { default: new Header({ children: [new Paragraph({ alignment: AlignmentType.RIGHT, children: [new TextRun({ text: header, size: 16, color: "808080" })] })] }) } : undefined,
      footers: { default: new Footer({ children: [new Paragraph({ alignment: AlignmentType.CENTER, children: [
        new TextRun({ text: (footer ? footer + "   ·   " : "") + "Page ", size: 16, color: "808080" }),
        new TextRun({ children: [PageNumber.CURRENT], size: 16, color: "808080" })] })] }) },
      children,
    }],
  });
}
async function save(name, d) {
  const buf = await Packer.toBuffer(d);
  fs.writeFileSync(path.join(OUT, name), buf);
}

(async () => {
// ======================================================== Catering price list 2027
await save("Catering price list 2027.docx", doc([
  T("Catering price list 2027"),
  P("**Funmi's Kitchen** · Bakery & catering · Columbus, Ohio · (614) 555-0108 · hello@funmiskitchen.example"),
  P("Prices are in US dollars, valid for events from January 1 to December 31, 2027. They replace the 2026 price list."),
  H1("Menu options (price per guest)"),
  table([
    ["Menu", "What's included", "Per guest", "Minimum"],
    ["Classic Buffet", "Jollof rice, grilled chicken, fried plantain, coleslaw, bread rolls", "$28", "20 guests"],
    ["West African Feast", "Jollof and fried rice, suya beef skewers, peppered chicken, moi moi, plantain, garden salad", "$34", "30 guests"],
    ["Garden Vegetarian", "Vegetable jollof, black-eyed bean stew, roasted vegetables, plantain, salad (fully vegan on request)", "$26", "20 guests"],
    ["Small Chops Reception", "Passed and platter canapés: puff-puff, spring rolls, samosas, mini suya skewers, mini meat pies", "$22", "25 guests"],
    ["Summer BBQ", "Grilled chicken thighs, suya burgers, corn on the cob, potato salad, slaw, bread rolls", "$31", "30 guests"],
    ["Premium Plated Dinner", "Three courses served at the table, with a choice of two mains", "$48", "40 guests"],
    ["Breakfast platters", "Pastries, fruit, puff-puff, yogurt pots, coffee and tea", "$16", "15 guests"],
  ], [2100, 4560, 1200, 1500]),
  H1("Add-ons"),
  table([
    ["Add-on", "Price"],
    ["Dessert table (cakes, chin chin, fruit tarts)", "$8 per guest"],
    ["Celebration cake, decorated to order", "From $95"],
    ["Beverage station (soft drinks, water, zobo, coffee and tea)", "$6 per guest"],
    ["Serving staff", "$35 per server per hour, minimum 4 hours. We recommend 1 server per 25 guests"],
    ["Chafing dishes and serving equipment", "$15 per dish"],
    ["Delivery within 15 miles of Columbus", "$40"],
    ["Delivery beyond 15 miles", "$40 plus $2 per extra mile"],
  ], [5760, 3600]),
  H1("Dietary needs"),
  B("Vegetarian, vegan, gluten-free, and halal versions of every menu at no extra charge, with 7 days' notice."),
  B("Every dish is labeled with the 14 major allergens on the day."),
  B("Our kitchen handles nuts and sesame. We take great care, but we can't guarantee any dish is free from traces."),
  H1("Booking terms"),
  B("A 30% deposit confirms your date. The balance is due 7 days before the event."),
  B("Final guest numbers are needed 10 days before the event. You can add guests up to 5 days before, but not remove them."),
  B("Cancellations more than 60 days before the event: deposit refunded minus a $100 admin fee. Within 60 days: deposit is non-refundable."),
  B("Prices exclude Ohio sales tax."),
], { footer: "Catering price list 2027" }));

// ======================================================== Call notes Harlow and Co
await save("Call notes Harlow and Co.docx", doc([
  T("Call notes: Harlow and Co"),
  P("Call with **Priya Shah**, Office Manager, Harlow and Co (architects, Short North). Wednesday, November 18, 2026, about 25 minutes. Notes by Funmi."),
  H2("The event"),
  B("Company summer party, **Friday, July 16, 2027**, 5 p.m. to 9 p.m."),
  B("On their office roof terrace (lift to the 4th floor, small prep room next to it, no full kitchen)."),
  B("About **120 guests**: staff plus partners. Priya will confirm by end of May."),
  B("Relaxed, outdoor, \"BBQ feel\". Priya loved the West African food at Riverside Credit Union's picnic last summer – that's how she heard about us."),
  B("They run their own bar. No drinks from us, except maybe water."),
  H2("Dietary needs"),
  B("1 vegan (Priya thinks – she'll check)."),
  B("About 6 vegetarians."),
  B("3 gluten-free."),
  B("**One severe nut allergy** – the managing partner's husband. Needs clear labels."),
  H2("Budget"),
  B("About **$6,500 for food and service**, not including drinks. \"Some flexibility if it's really good.\""),
  H2("What she cares about most"),
  B("**No long lines.** Last year's caterer had a 30-minute wait for food and people complained for weeks."),
  B("Clear allergen labels."),
  B("Food that works standing up – people will be mingling."),
  H2("Other"),
  B("Asked about dessert. Maybe a cake with their logo? \"Nice to have.\""),
  B("Wants the quote by **Friday, December 4**."),
  B("Mentioned their video producer might film the party for a careers video. Ask if that's OK with our staff."),
  H2("My thoughts"),
  B("BBQ or West African Feast? Or Small Chops first, then BBQ?"),
  B("Need at least 5 servers to avoid lines. Two serving points."),
  B("Check the roof terrace for power for hot-holding."),
]));

// ======================================================== Proposal Riverside 2026 (last year's, with leftovers and an unsupported claim)
await save("Proposal Riverside 2026.docx", doc([
  T("Catering proposal: Riverside Credit Union staff picnic"),
  P("Prepared for **Dan Morales**, HR Manager, Riverside Credit Union · Prepared by Funmi Adebayo, Funmi's Kitchen · April 2, 2026"),
  H1("About Funmi's Kitchen"),
  P("Funmi's Kitchen is a family-run bakery and catering business in Columbus, Ohio. We've cooked for weddings, offices, churches, and community groups since 2018. All our ingredients are locally sourced from Ohio farms, and everything is cooked fresh on the day."),
  H1("Your event"),
  table([
    ["Detail", "As discussed"],
    ["Event", "Staff summer picnic"],
    ["Date and time", "Friday, August 14, 2026, 12 p.m. to 3 p.m."],
    ["Place", "Schiller Park shelter house, German Village"],
    ["Guests", "90 (staff and families, including about 25 children)"],
    ["Dietary needs", "4 vegetarian, 2 gluten-free, 1 dairy-free"],
  ], [2800, 6560]),
  H1("Menu options"),
  P("We suggest one of these menus. Prices are per guest."),
  table([
    ["Menu", "Per guest", "Total for 90 guests"],
    ["Summer BBQ", "$28", "$2,520"],
    ["West African Feast", "$30", "$2,700"],
    ["Classic Buffet", "$25", "$2,250"],
  ], [4560, 2000, 2800]),
  P("Children under 10 are charged at half price. Add a dessert table for $7 per guest."),
  H1("Service and staffing"),
  B("4 servers for 4 hours at $30 per server per hour: $480."),
  B("We bring chafing dishes, serving tables, and compostable plates and cutlery at no extra charge."),
  B("Two serving points, so no one waits more than five minutes."),
  B("Every dish labeled with allergens."),
  H1("A free tasting"),
  P("As a thank-you for choosing us, we offer a free tasting for up to four people at our kitchen, two to three weeks before the event."),
  H1("Planning a wedding?"),
  P("Ask about our wedding packages, from intimate gatherings of 40 to celebrations of 300. Every wedding package includes a tasting for the couple, a dedicated event manager, and a hand-decorated celebration cake."),
  H1("Next steps"),
  numbered(["Choose your menu and confirm guest numbers by July 15, 2026.",
            "Pay a 25% deposit to confirm the date.",
            "We'll call you a week before to confirm final details."]),
  P("Thank you for considering Funmi's Kitchen. We'd love to cook for your team."),
  P("Funmi Adebayo · (614) 555-0108 · hello@funmiskitchen.example"),
].flat(), { footer: "Proposal for Riverside Credit Union" }));

// ======================================================== Staff guide (fallback for Ch 2.3 export and Ch 2.12 Audio Overview)
await save("Funmi's Kitchen staff guide.docx", doc([
  T("Funmi's Kitchen: guide for new part-time staff"),
  P("Welcome to the team! Please read this guide before your first shift and keep it handy."),
  H1("Opening the bakery"),
  numbered(["Arrive by **6:30 a.m.** Use the back door on Elm Alley. The code is on the card Funmi gave you.",
            "Turn off the alarm within 30 seconds. If it goes off, call Funmi straight away.",
            "Switch on the ovens and the proofing cabinet first. They take 20 minutes to heat.",
            "Check the fridge and freezer temperatures and write them on the log sheet by the sink.",
            "Put out the bread and pastries baked by the early shift. Label anything with nuts.",
            "Unlock the front door at **7:30 a.m.** sharp."]),
  H1("Food hygiene basics"),
  B("Wash your hands for 20 seconds when you arrive, after breaks, after touching your face or phone, and after handling raw eggs or meat."),
  B("Tie long hair back and wear a clean apron. No jewelry except a plain band."),
  B("Fridges must be at 41°F (5°C) or below. If a reading is higher, tell the shift lead."),
  B("Use the red boards for raw meat and the green boards for everything else."),
  B("If a customer asks about allergens, never guess. Check the allergen folder or ask the shift lead."),
  H1("Closing up"),
  B("Wrap and date anything left over. Day-old bread goes in the donation crate for St. Anne's Church."),
  B("Clean surfaces, sweep and mop, and empty the trash."),
  B("Turn off the ovens, set the alarm, and lock the back door."),
  H1("Who to call if something goes wrong"),
  table([
    ["Situation", "Call"],
    ["Anyone is hurt or unwell", "911 first, then Funmi"],
    ["Alarm, keys, or anything about the building", "Funmi Adebayo, (614) 555-0108"],
    ["Oven, fridge, or equipment fault", "Shift lead, then Kofi at Buckeye Kitchen Repairs, (614) 555-0181"],
    ["A customer complaint you can't solve", "Shift lead"],
    ["You're sick or running late", "Text Funmi at least 2 hours before your shift"],
  ], [4680, 4680]),
  P("Thank you for helping us bake for Columbus!", { run: { italics: true } }),
].flat(), { footer: "Staff guide" }));

// ======================================================== This week's specials (fallback for Ch 2.3 web page)
await save("This week's specials.docx", doc([
  T("This week's specials"),
  P("Funmi's Kitchen · 412 Elm Street, Columbus, OH · Week of December 7, 2026"),
  table([
    ["Special", "Price (US$)"],
    ["Ginger and orange loaf cake", "$18"],
    ["Puff-puff with cinnamon sugar (box of 12)", "$11"],
    ["Plantain and black bean hand pies (2)", "$9"],
    ["Holiday chin chin gift bag", "$8"],
    ["Jollof rice family tray (serves 4)", "$32"],
  ], [6360, 3000]),
  H2("Opening hours"),
  B("Tuesday to Friday: 7:30 a.m. – 4 p.m."),
  B("Saturday: 8 a.m. – 2 p.m."),
  B("Sunday and Monday: closed"),
  H2("Order ahead"),
  P("Order form: https://funmiskitchen.example/order (replace with your own Google Form link before you share the page)"),
]));

// ======================================================== Q3 team report (Ch 2.5)
await save("Q3 team report.docx", doc([
  T("Insights team: Q3 2026 report"),
  P("Hartwell & Co · Prepared by Helen Park, Insights Team Manager · October 9, 2026 · Figures from Jordan Vang (see Q3 requests data)"),
  H1("Summary"),
  P("Demand for analysis grew sharply this year while the team stayed the same size. In Q3 2026 we received **854 requests**, up **40%** on Q3 2025 (610). With the same four analysts, the median time to complete a request rose from **3.2 to 5.9 working days** in September, and **37 requests** were still open at the end of the quarter, compared with 12 a year ago."),
  P("I'm asking for approval to hire **one additional analyst** in Q1 2027."),
  H1("Demand"),
  B("Total requests: 610 in Q3 2025, 854 in Q3 2026 (+40%)."),
  B("Every type of request grew. Dashboard changes grew fastest, from 125 to 211 (+69%), driven by the new sales dashboards."),
  B("Requests per analyst rose from about 153 to about 214 a quarter."),
  B("Sales (251) and Finance (198) were the largest requesters in Q3 2026."),
  table([
    ["Request type", "Q3 2025", "Q3 2026", "Change"],
    ["Ad-hoc reports", "250", "335", "+34%"],
    ["Dashboard changes", "125", "211", "+69%"],
    ["Data extracts", "171", "227", "+33%"],
    ["Forecasts", "64", "81", "+27%"],
    ["**Total**", "**610**", "**854**", "**+40%**"],
  ], [3360, 2000, 2000, 2000]),
  H1("Turnaround and backlog"),
  B("Median turnaround in September: 3.2 working days (2025) and 5.9 working days (2026)."),
  B("Open requests at quarter end: 12 (2025) and 37 (2026)."),
  B("Overtime averaged 9% of contracted hours in Q3, up from 2%."),
  H1("Highlights"),
  B("Jordan launched the customer churn dashboard, now used weekly by the Sales leadership team."),
  B("Dana automated the monthly finance extract, saving about 6 hours a month."),
  B("We trained 40 colleagues to use self-service reports."),
  H1("Risks"),
  B("Q4 forecasts for every department are due on December 11, the team's busiest period."),
  B("Two analysts have more than 10 days of leave to take before year end."),
  B("If the backlog keeps growing at this rate, it could pass 60 open requests by March."),
  H1("Recommendation"),
  P("Approve one additional analyst (salary band B, about $78,000 a year plus benefits), starting in Q1 2027. This would bring requests per analyst back to about 171 a quarter, close to last year's level, and let us clear the backlog by the end of Q2 2027."),
].flat(), { footer: "Q3 team report" }));

// ======================================================== Team meeting notes, November 12 (Ch 2.6 fallback, Gemini-notes style)
await save("Team meeting notes, November 12.docx", doc([
  T("Insights team weekly meeting"),
  P("**Notes by Gemini** · Thursday, November 12, 2026 · Invited: Helen Park, Dana Novak, Jordan Vang, Sam Patel"),
  P("Attachments: Q3 team report", { run: { color: "555555" } }),
  H1("Summary"),
  P("Helen Park confirmed she will present the Q3 report to senior managers on December 3, asking for one additional analyst. The team discussed the sales dashboard launch, which is at risk because the overnight data refresh is failing. Jordan Vang joined late and agreed to fix the refresh by November 19, and the group agreed to keep the November 30 launch date. The team also agreed to freeze new dashboard requests until December 1 to reduce the backlog of 37 open requests."),
  H1("Details"),
  B("**Q3 report:** Helen Park will present on December 3. The main request is one extra analyst. Helen asked Dana Novak to draft a one-page job description for the role before the presentation."),
  B("**Sales dashboard launch:** The launch is planned for November 30, but the overnight data refresh is failing. Dana Novak suggested that maybe the team should move the launch to January, because December is busy for the sales team. Helen Park wanted Jordan Vang's view before deciding."),
  B("**Data refresh fix:** Jordan Vang thinks the problem is the new finance table and said he can have a fix by November 19. Helen Park said the team would keep the November 30 launch date, and the group agreed."),
  B("**Request freeze:** The team agreed to freeze new dashboard requests until December 1 so it can catch up on the backlog. Jordan Vang asked who would tell the sales team. Helen Park said someone needs to email them this week."),
  B("**Q4 forecasts:** Q4 forecasts are due on December 11, and Jordan Vang is leading them."),
  B("**Planning day:** Dana Novak said the team should book a room for the January planning day."),
  H1("Suggested next steps"),
  B("Jordan Vang will fix the dashboard data refresh by November 19."),
  B("Dana Novak will draft a one-page job description for the analyst role."),
  B("Jordan Vang will lead the Q4 forecasts, due December 11."),
  B("Someone will email the sales team about the dashboard request freeze this week."),
  B("Book a room for the January planning day."),
  gap(),
  P("You should review Gemini's notes to make sure they're accurate.", { run: { italics: true, color: "777777", size: 18 } }),
]));

// ======================================================== Orchard Barn caterer agreement (Ch 2.7 Word file)
await save("Orchard Barn caterer agreement.docx", doc([
  T("Outside Caterer Agreement"),
  P("**The Orchard Barn at Willow Creek** · 3150 Willow Creek Road, Galena, OH · (740) 555-0144 · events@orchardbarn.example"),
  P("This agreement is between The Orchard Barn at Willow Creek LLC (\"the Venue\") and **Funmi's Kitchen**, owned by Funmi Adebayo (\"the Caterer\"), for the event described below. Please read it carefully, sign it, and return it with the deposit."),
  H1("1. Event details"),
  table([
    ["Item", "Details"],
    ["Event", "Wedding reception of Amara Okeke and Daniel Marsh"],
    ["Date", "Saturday, August 21, 2027"],
    ["Guests", "140 (final number to be confirmed by August 7, 2027)"],
    ["Ceremony", "4:00 p.m., Orchard Lawn"],
    ["Reception", "5:00 p.m. to 10:30 p.m., Main Barn"],
  ], [2800, 6560]),
  H1("2. Fees and deposit"),
  ...numbered([
    "The Caterer will pay an **outside caterer access fee of $450**, due 30 days before the event (by July 22, 2027).",
    "The Caterer will pay a **refundable damage and cleaning deposit of $500** when signing this agreement. The Venue will return the deposit within 14 days after the event, less the cost of any damage, extra cleaning, or waste removal.",
    "Late payment of the access fee may result in the Caterer being refused access on the day.",
  ]),
  H1("3. Cancellation"),
  ...numbered([
    "If the Caterer cancels **more than 90 days** before the event, the Venue will refund the damage deposit in full.",
    "If the Caterer cancels **90 days or fewer** before the event, the Caterer forfeits the damage deposit and must also pay a **$250 late cancellation fee**.",
    "If the couple cancels the event, the Venue will refund the Caterer's deposit and access fee in full.",
    "If the Venue can't host the event because of fire, severe weather, or another event outside its control, it will refund all payments in full and will have no further liability.",
  ]),
  H1("4. Caterer's responsibilities on the day"),
  ...numbered([
    ["Arrival and setup", ["The Caterer may arrive **no earlier than 11:00 a.m.** and must use the service entrance on the north side of the Main Barn.",
                           "Vehicles must be moved to the staff parking area after unloading."]],
    ["Kitchen", ["The Caterer may use the warming kitchen (two warming ovens, one commercial fridge, a three-bowl sink). There is no cooking range or open-flame equipment.",
                 "Chafing fuel must be the gel or wick type. No open flames inside the barn other than the Venue's own candles."]],
    ["Service", ["Food service must end by **10:30 p.m.**",
                 "The Caterer must provide enough staff to clear tables during the reception. The Venue recommends one server per 20 guests."]],
    ["Cleanup", ["The warming kitchen must be cleaned and vacated by **11:30 p.m.**",
                 "The Caterer must remove all food waste from the property. The Venue's dumpsters are for recycling and general waste only."]],
    ["Alcohol", ["The Caterer must not serve alcohol. All bar service is provided by the Venue's licensed bar staff."]],
  ]),
  H1("5. Insurance and permits"),
  ...numbered([
    "The Caterer must provide a certificate of general liability insurance of at least **$1,000,000**, naming the Venue as an additional insured, by **July 21, 2027**.",
    "The Caterer must hold a current food service license from its local health department and provide a copy with the insurance certificate.",
    "All kitchen staff must wear closed-toe shoes.",
  ]),
  H1("6. Liability"),
  P("The Caterer is responsible for the safety of the food it serves and for any injury or damage caused by its staff or equipment. The Venue is not responsible for the Caterer's equipment or personal property left on site."),
  H1("7. Signatures"),
  table([
    ["The Venue", "The Caterer"],
    ["Signed: ______________________\nName: Claire Donnelly, Events Manager\nDate: _______________", "Signed: ______________________\nName: Funmi Adebayo, Funmi's Kitchen\nDate: _______________"],
  ], [4680, 4680]),
].flat(), { header: "The Orchard Barn at Willow Creek – Outside Caterer Agreement (v3, Nov 2026)", footer: "Initial each page: ______" }));

console.log("docs done");
})();
