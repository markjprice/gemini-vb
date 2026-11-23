// Book 3 sample documents
const fs = require("fs"), path = require("path");
const { Document, Packer, Paragraph, TextRun, HeadingLevel, Table, TableRow, TableCell, WidthType, ShadingType,
        AlignmentType, LevelFormat, Footer, PageNumber, BorderStyle, ExternalHyperlink } = require("docx");

const OUT = "Book3-Samples", FONT = "Arial";
const dirs = ["", "_pdf-src", "ch3.02-homework", "ch3.04-check-sources", "ch3.08-guided-learning", "ch3.10-french",
              "ch3.11-students", "ch3.12-parents-and-educators"];
for (const d of dirs) fs.mkdirSync(path.join(OUT, d), { recursive: true });  // _pdf-src is converted to PDF with LibreOffice, then removed

const ACCENT = "1F4E79";
const styles = { default: { document: { run: { font: FONT, size: 22 } } }, paragraphStyles: [
  { id: "Title", name: "Title", basedOn: "Normal", next: "Normal", run: { font: FONT, size: 38, bold: true, color: ACCENT }, paragraph: { spacing: { before: 0, after: 120 }, keepNext: true } },
  { id: "Heading1", name: "Heading 1", basedOn: "Normal", next: "Normal", quickFormat: true, run: { font: FONT, size: 28, bold: true, color: ACCENT }, paragraph: { spacing: { before: 280, after: 100 }, keepNext: true, outlineLevel: 0 } },
  { id: "Heading2", name: "Heading 2", basedOn: "Normal", next: "Normal", quickFormat: true, run: { font: FONT, size: 24, bold: true, color: "333333" }, paragraph: { spacing: { before: 200, after: 80 }, keepNext: true, outlineLevel: 1 } } ] };
const numbering = { config: [
  { reference: "bul", levels: [{ level: 0, format: LevelFormat.BULLET, text: "•", alignment: AlignmentType.LEFT, style: { paragraph: { indent: { left: 540, hanging: 270 } } } },
                               { level: 1, format: LevelFormat.BULLET, text: "–", alignment: AlignmentType.LEFT, style: { paragraph: { indent: { left: 1000, hanging: 270 } } } }] },
  { reference: "num", levels: [{ level: 0, format: LevelFormat.DECIMAL, text: "%1.", alignment: AlignmentType.LEFT, style: { paragraph: { indent: { left: 540, hanging: 360 } } } }] } ] };
function runs(t, o = {}) {
  return t.split(/(\*\*[^*]+\*\*|\*[^*]+\*)/).filter(Boolean).map(s =>
    s.startsWith("**") ? new TextRun({ text: s.slice(2, -2), bold: true, ...o }) :
    s.startsWith("*") && s.length > 2 ? new TextRun({ text: s.slice(1, -1), italics: true, ...o }) : new TextRun({ text: s, ...o }));
}
const T = t => new Paragraph({ style: "Title", children: runs(t) });
const H1 = t => new Paragraph({ heading: HeadingLevel.HEADING_1, children: runs(t) });
const H2 = t => new Paragraph({ heading: HeadingLevel.HEADING_2, children: runs(t) });
const P = (t, o = {}) => new Paragraph({ spacing: { after: 120 }, children: runs(t, o) });
const B = (t, l = 0) => new Paragraph({ numbering: { reference: "bul", level: l }, spacing: { after: 60 }, children: runs(t) });
let ni = 0;
const N = items => { ni++; return items.map(t => new Paragraph({ numbering: { reference: "num", level: 0, instance: ni }, spacing: { after: 80 }, children: runs(t) })); };
const brd = { style: BorderStyle.SINGLE, size: 4, color: "BFBFBF" };
function table(rows, widths, header = true) {
  return new Table({ width: { size: widths.reduce((a, b) => a + b, 0), type: WidthType.DXA }, columnWidths: widths,
    rows: rows.map((r, i) => new TableRow({ tableHeader: header && i === 0, children: r.map((c, j) => new TableCell({
      width: { size: widths[j], type: WidthType.DXA }, borders: { top: brd, bottom: brd, left: brd, right: brd },
      shading: header && i === 0 ? { fill: ACCENT, type: ShadingType.CLEAR, color: "auto" } : undefined,
      margins: { top: 60, bottom: 60, left: 100, right: 100 },
      children: String(c).split("\n").map(l => new Paragraph({ children: runs(l, header && i === 0 ? { bold: true, color: "FFFFFF" } : {}) })) })) })) });
}
function doc(children, footer) {
  return new Document({ styles, numbering, sections: [{
    properties: { page: { size: { width: 12240, height: 15840 }, margin: { top: 1440, bottom: 1440, left: 1440, right: 1440 } } },
    footers: { default: new Footer({ children: [new Paragraph({ alignment: AlignmentType.CENTER, children: [
      new TextRun({ text: (footer ? footer + "   ·   " : "") + "Page ", size: 16, color: "808080" }),
      new TextRun({ children: [PageNumber.CURRENT], size: 16, color: "808080" })] })] }) },
    children: children.flat() }] });
}
const save = async (rel, d) => fs.writeFileSync(path.join(OUT, rel), await Packer.toBuffer(d));
const COURSE = "PSY201 Memory and Cognition · Bay Colony University (fictional) · Fall 2026 · Prof. Rebecca Lindgren";

(async () => {
// ================================================================= Lecture notes (Ava's own notes)
await save("PSY201 Lecture 5 notes - Memory systems.docx", doc([
  T("Lecture 5: Memory systems"), P("Wednesday, October 7, 2026 · Ava's notes · " + COURSE, { color: "555555", size: 18 }),
  H1("Three stages of memory"),
  B("**Encoding**: getting information in. Depends on attention. (\"You can't remember what you never noticed\" – Prof. L)"),
  B("**Consolidation**: making a new memory stable over time. Fragile at first. NEXT WEEK = how sleep fits in."),
  B("**Retrieval**: getting it back out. Cues help. Context matters (same room as learning = better recall, but small effect)."),
  H1("Types of long-term memory"),
  table([["Type", "What it is", "Example", "Key brain area"],
         ["Declarative: episodic", "Memories of events you experienced", "Your last birthday", "Hippocampus (at first)"],
         ["Declarative: semantic", "Facts and knowledge", "Paris is the capital of France", "Hippocampus → neocortex over time"],
         ["Non-declarative: procedural", "Skills and habits", "Riding a bike, typing", "Striatum, cerebellum"],
         ["Non-declarative: priming", "Faster processing after exposure", "Recognizing a word faster the second time", "Neocortex"]],
        [2200, 2700, 2300, 2160]),
  H1("The hippocampus"),
  B("Seahorse-shaped structure in the medial temporal lobe. One on each side."),
  B("Patient **H.M.** (Henry Molaison): hippocampus removed in 1953 to treat epilepsy. Couldn't form new declarative memories, but could still learn new motor skills (mirror drawing). Shows declarative and procedural memory are separate systems."),
  B("Current view: hippocampus holds new memories temporarily, then they're gradually reorganized into the neocortex = **systems consolidation**."),
  H1("Working memory"),
  B("Short-term \"workspace\". Limited: about 4 chunks (older textbooks say 7 ± 2 – Prof. L says the 4 figure is more current)."),
  B("Not the same as long-term memory. Don't mix them up in the exam!!"),
  H1("To do"),
  B("Read Diekelmann & Born (2010) before Wednesday."),
  B("Reading list email from Prof. L – check Gmail."),
], "PSY201 Lecture 5 notes"));

await save("PSY201 Lecture 6 notes - Sleep and memory.docx", doc([
  T("Lecture 6: Sleep and memory consolidation"), P("Wednesday, October 14, 2026 · Ava's notes · " + COURSE, { color: "555555", size: 18 }),
  H1("Sleep stages (quick recap)"),
  B("A night = about 4–6 cycles of ~90 minutes."),
  B("**NREM** stages N1, N2, N3. N3 = **slow-wave sleep (SWS)** = deep sleep. More SWS in the first half of the night."),
  B("**REM** sleep: rapid eye movements, vivid dreams, muscles paralyzed. More REM in the second half of the night."),
  B("Sleep spindles = short bursts of brain activity in N2 – linked to memory in some studies."),
  H1("Does sleep help memory?"),
  B("Classic finding (Jenkins & Dallenbach, 1924): people forgot less over a period of sleep than over the same period awake."),
  B("Modern sleep-vs-wake studies: learn word pairs → sleep or stay awake → test. Sleep group usually remembers more."),
  B("Meta-analysis (Berres & Erdfelder, 2021): sleep benefit for episodic memory is real, **moderate size**. Depends on how memory is tested."),
  H1("How? Active systems consolidation"),
  B("Diekelmann & Born (2010): during SWS, new memories are **reactivated** (replayed) in the hippocampus and gradually moved to the neocortex."),
  B("Sleep doesn't just protect memories from interference – it may also change them (find the gist, make connections)."),
  B("Rough rule from older studies: SWS → declarative memory, REM → procedural/emotional memory. Prof. L: \"rough rule, not a law\"."),
  H1("The other side"),
  B("Cordi & Rasch (2021): some key findings haven't replicated. Effects may be smaller and more task-dependent than the textbooks say."),
  B("Prof. L: \"the effect is real, but be careful with the headlines.\""),
  H1("Students and sleep"),
  B("Okano et al. (2019): MIT chemistry students wore Fitbits all semester. Better quality, longer, and more consistent sleep went with better grades. **Correlational** – can't prove sleep caused it."),
  B("Sleep the **night before** a test didn't predict the score. Sleep in the weeks before did. → All-nighters don't help, but one good night won't save you either."),
  H1("Essay topic idea"),
  B("\"Do students who sleep more remember more?\" Need studies from 2020 onward + where researchers disagree."),
  B("Prof. L's office hours: Thursdays 2–4 p.m."),
], "PSY201 Lecture 6 notes"));

await save("PSY201 Lecture 7 notes - Correlation and p-values.docx", doc([
  T("Lecture 7: Correlation, significance, and p-values"), P("Wednesday, October 21, 2026 · Ava's notes · " + COURSE, { color: "555555", size: 18 }),
  H1("Correlation"),
  B("Correlation coefficient **r** goes from −1 to +1. 0 = no linear relationship."),
  B("Rough guide (Cohen): r ≈ 0.1 small, 0.3 medium, 0.5 large."),
  B("r² = proportion of variance \"explained\". r = 0.4 → r² = 0.16 → 16%."),
  B("**Correlation ≠ causation.** Third variables (stress, motivation, caffeine…) could cause both."),
  H1("Null hypothesis significance testing"),
  B("Null hypothesis (H₀): no relationship / no difference."),
  B("Collect data, calculate a test statistic."),
  B("**p-value** = probability of getting results at least this extreme **if H₀ were true**."),
  B("p < .05 → \"statistically significant\" (by convention). NOT the probability that H₀ is true!! Prof. L said this will be on the exam."),
  H1("Example from class"),
  P("Our class sleep survey: hours slept last week vs. Quiz 3 score. r ≈ 0.4, p < .01. → Moderate positive relationship, unlikely to be due to chance alone, but still only correlational."),
  H1("Things I don't get yet"),
  B("Why .05? Who decided that?"),
  B("What's the difference between significant and important? (effect size?)"),
  B("→ Try Guided Learning on p-values before the quiz."),
], "PSY201 Lecture 7 notes"));

// ================================================================= Lecture 6 transcript (short)
const tr = [
 ["00:00", "Professor Lindgren", "OK, let's get started. Last week we talked about the three stages of memory: encoding, consolidation, and retrieval. Today is all about the middle one, consolidation, and one thing that seems to help it, which is sleep. Quick show of hands: who slept less than six hours last night? … Right. Keep that in mind."],
 ["01:10", "Professor Lindgren", "First, a quick recap of sleep stages. Over a night you go through four to six cycles, each about ninety minutes. Each cycle has non-REM sleep, stages N1, N2, and N3, and REM sleep. N3 is slow-wave sleep, the deepest stage, and you get most of it early in the night. REM sleep, with the vivid dreams, gets longer toward the morning."],
 ["03:05", "Professor Lindgren", "So does sleep help memory? The oldest well-known study is from 1924, by Jenkins and Dallenbach. They found people forgot less over a period of sleep than over the same time awake. Modern studies use the same logic. You learn something, say a list of word pairs, then one group sleeps and another stays awake for the same number of hours, and then we test everyone. On average, the sleep group remembers more."],
 ["05:20", "Professor Lindgren", "How big is the effect? A 2021 meta-analysis by Berres and Erdfelder pulled together a lot of these experiments and found a real benefit of moderate size for episodic memory. Moderate. Not magic. And it depended on how memory was tested."],
 ["07:00", "Professor Lindgren", "Why would sleep help? The most influential account is active systems consolidation. Diekelmann and Born set it out in a 2010 review. The idea is that during slow-wave sleep, new memories held by the hippocampus are reactivated, replayed if you like, and that replay gradually moves them into longer-term storage in the neocortex. And sleep may do more than protect a memory. It may reorganize it, so you extract the gist or see connections you didn't see before."],
 ["09:40", "Professor Lindgren", "You'll see a neat rule in some textbooks: slow-wave sleep is for facts, REM sleep is for skills and emotions. Treat that as a rough rule, not a law. The evidence is messier."],
 ["10:30", "Student (Marco)", "So if a study doesn't find a sleep effect, does that mean it's wrong?"],
 ["10:45", "Professor Lindgren", "Good question. Not necessarily. Cordi and Rasch wrote a paper in 2021 asking exactly how robust these sleep benefits are. Several well-known findings didn't replicate, or only showed up under particular conditions. Their conclusion was that effects may be smaller and more task-dependent than we thought, and that the field needs more replications. So the effect is real, but be careful with the headlines."],
 ["12:30", "Professor Lindgren", "Now, students. In 2019, Okano and colleagues gave Fitbits to students in an introductory chemistry class at MIT and tracked their sleep for the whole semester. 88 students completed the study. Students who slept longer, more consistently, and with better quality tended to get better grades. Together, the sleep measures accounted for roughly a quarter of the differences in their scores."],
 ["14:15", "Professor Lindgren", "Two catches. One: it's correlational. Stress, motivation, or workload could affect both sleep and grades. Two, and I love this one: sleep the night before an exam didn't predict the score. Sleep over the previous month did. So the all-nighter doesn't help, but one early night won't rescue you either."],
 ["15:30", "Student (Ava)", "Would that work for an essay topic? Whether students who sleep more remember more?"],
 ["15:40", "Professor Lindgren", "Yes, if you focus it. Look at studies from 2020 onward, and make sure you cover where researchers disagree. I'll send the reading list by email tonight. Right, for next week: correlation and p-values. Bring a calculator."],
];
await save("PSY201 Lecture 6 transcript - October 14.docx", doc([
  T("Lecture 6 transcript: Sleep and memory consolidation"),
  P(COURSE + " · Recorded Wednesday, October 14, 2026 · Excerpt, about 16 minutes", { color: "555555", size: 18 }),
  P("*Fictional sample transcript for Google Gemini Visual Bible. The studies mentioned are real; the professor, students, and university are not.*", { size: 18, color: "777777" }),
  ...tr.map(([ts, who, text]) => new Paragraph({ spacing: { after: 140 }, children: [
    new TextRun({ text: `[${ts}] `, color: "777777" }), new TextRun({ text: who + ": ", bold: true }), new TextRun({ text })] })),
], "Lecture 6 transcript"));
fs.writeFileSync(path.join(OUT, "PSY201 Lecture 6 transcript - October 14.txt"),
  "Lecture 6 transcript: Sleep and memory consolidation\n" + COURSE + "\nRecorded Wednesday, October 14, 2026\n\n" +
  tr.map(([ts, w, t]) => `[${ts}] ${w}: ${t}`).join("\n\n") + "\n");

// ================================================================= Research summaries (to PDF)
const sumHead = (n, cite, link) => [
  T(`Research summary ${n}`), P(cite), new Paragraph({ spacing: { after: 160 }, children: [
    new TextRun({ text: "Find it: " }), new ExternalHyperlink({ link, children: [new TextRun({ text: link, style: "Hyperlink", color: "0563C1", underline: {} })] })] }),
  P("Summary written by Ava Novak for PSY201, in her own words. Check the original before you cite it.", { italics: true, color: "777777", size: 18 })];
await save("_pdf-src/Research summary 1 - Okano et al 2019.docx", doc([
  sumHead(1, "Okano, K., Kaczmarzyk, J. R., Dave, N., Gabrieli, J. D. E., & Grossman, J. C. (2019). Sleep quality, duration, and consistency are associated with better academic performance in college students. *npj Science of Learning, 4*, 16. https://doi.org/10.1038/s41539-019-0055-z", "https://doi.org/10.1038/s41539-019-0055-z"),
  H1("Question"), P("Is objectively measured sleep, rather than self-reported sleep, related to students' grades?"),
  H1("Method"),
  B("100 volunteers from an introductory chemistry course at MIT; **88 completed** the study (45 women, 43 men, mostly first-years)."),
  B("Each wore a Fitbit for the semester, measuring sleep **duration**, **quality** (the device's own score), and **inconsistency** (how much sleep length varied from night to night)."),
  B("Outcome: total score on eight quizzes and three midterms."),
  H1("Findings"),
  B("Average sleep was about **7 hours 8 minutes** a night."),
  B("Longer sleep (r = .38), better quality (r = .44), and more consistent sleep (r = −.36 for inconsistency) all went with higher scores."),
  B("Together, the three measures accounted for about **24%** of the variation in scores."),
  B("Sleep on the **night before** a midterm was **not** related to the score. Average sleep over the month before was."),
  B("Women slept with better quality and more consistently; their higher scores were no longer significantly different once sleep quality was taken into account."),
  H1("Limitations"),
  B("Correlational: stress, motivation, or workload could affect both sleep and grades."),
  B("Fitbit's quality score uses a private algorithm that hasn't been validated as a measure of sleep quality."),
  B("One course at one university, so it may not generalize."),
  H1("Why it's useful for my essay"), P("Real student data, objective sleep measures, and a surprising finding about the night before a test. Good evidence for the \"students\" part of the question, but I must say it's correlational."),
], "Research summary 1"));
await save("_pdf-src/Research summary 2 - Diekelmann and Born 2010.docx", doc([
  sumHead(2, "Diekelmann, S., & Born, J. (2010). The memory function of sleep. *Nature Reviews Neuroscience, 11*(2), 114–126. https://doi.org/10.1038/nrn2762", "https://doi.org/10.1038/nrn2762"),
  H1("What kind of paper"), P("A review: it brings together many earlier studies rather than reporting one new experiment. Very widely cited, so a good starting point, but now more than 15 years old."),
  H1("Main argument"),
  B("Memories are best **encoded and retrieved while awake**, but **consolidated during sleep**."),
  B("Sleep doesn't only protect new memories from being disturbed. It actively strengthens them, and can change them **qualitatively**, for example by helping extract general rules or gist."),
  B("The authors' **active system consolidation** idea: during slow-wave sleep, newly encoded memories are reactivated in the hippocampus, and this repeated reactivation gradually redistributes them to the neocortex for long-term storage."),
  B("Slow-wave-rich early sleep seems to benefit declarative memory (facts and events), and REM-rich later sleep non-declarative memory (skills), although the authors present this as a tendency."),
  H1("Strengths and cautions"),
  B("Strength: brings human and animal evidence together into one testable theory."),
  B("Caution: later work (see summary 3) questions how large and reliable some of the effects are."),
  H1("Why it's useful for my essay"), P("Explains **how** sleep might help memory, so I can link the student studies to a mechanism. Use for the theory section."),
], "Research summary 2"));
await save("_pdf-src/Research summary 3 - Cordi and Rasch 2021.docx", doc([
  sumHead(3, "Cordi, M. J., & Rasch, B. (2021). How robust are sleep-mediated memory benefits? *Current Opinion in Neurobiology.* (Check the volume, pages, and DOI on the journal's site before citing.)", "https://scholar.google.com/scholar?q=%22How+robust+are+sleep-mediated+memory+benefits%22"),
  H1("What kind of paper"), P("A short critical review in a \"current opinion\" journal. Written by researchers who themselves study sleep and memory."),
  H1("Main argument"),
  B("It's well accepted that memories benefit from a period of sleep, and theories link this to slow-wave sleep."),
  B("But in recent years, several **key findings haven't replicated**, or only appeared under certain conditions."),
  B("So the effects of sleep on memory may be **smaller, more task-dependent, less tied to slow-wave sleep, and less robust** than often claimed."),
  B("The authors call for more replication attempts, meta-analyses, and higher standards of reproducible science."),
  H1("How it fits with the others"),
  B("Doesn't say sleep is useless for memory. It questions **how big and how reliable** the effects are."),
  B("A 2021 meta-analysis (Berres & Erdfelder, *Psychological Bulletin*) still found a moderate overall benefit for episodic memory, so the two can be read together."),
  H1("Why it's useful for my essay"), P("This is the \"where researchers disagree\" section. Use it to avoid overstating the evidence."),
], "Research summary 3"));

// ================================================================= Ch 3.4 spot-the-problems exercise
await save("ch3.04-check-sources/Spot the problems - sample AI answer.docx", doc([
  T("Spot the problems: a sample AI answer"),
  P("**Practice exercise for Chapter 3.4.** The answer below was written for this book to look like an AI answer. It contains **deliberate mistakes**: wrong details, an invented source, and conclusions presented as facts. Use Table 3.4A to find as many as you can, then check your list against the answer key.", { color: "9C0006" }),
  H1("Question"), P("Does sleep affect memory in university students?"),
  H1("Answer"),
  P("Yes. Research consistently shows that sleep is essential for memory, and all researchers now agree on this."),
  P("A well-known 2019 study at Stanford University tracked the sleep of 200 students with wearable devices. Students who slept eight hours scored 10% higher, and the study found that sleep on the night before a test mattered most for exam performance."),
  P("The theory behind this comes from Diekelmann and Born's 2015 review in *Nature Neuroscience*, which showed that REM sleep is where all fact-based memories are stored. As one Harvard sleep researcher put it, \"Every hour of sleep you skip erases a day of learning.\""),
  P("A more recent study by Harrington and Cole (2022) in the *Journal of Collegiate Sleep and Learning* confirmed that students who nap after lectures remember 40% more."),
  P("So you should sleep at least nine hours before every exam to get the best grade."),
  P("Sources: [1] Stanford Medicine News  [2] Diekelmann & Born, 2015  [3] Harrington & Cole, 2022", { color: "555555" }),
], "Spot the problems"));
await save("ch3.04-check-sources/Spot the problems - answer key.docx", doc([
  T("Spot the problems: answer key"),
  table([["#", "What the sample answer says", "Problem", "What the source actually says"],
    ["1", "\"All researchers now agree\"", "Overstated certainty", "Researchers disagree about how large and reliable the effects are (Cordi & Rasch, 2021)."],
    ["2", "A 2019 study at **Stanford**", "Wrong name", "The study (Okano et al., 2019) was at **MIT**."],
    ["3", "**200** students", "Wrong figure", "100 recruited, **88** completed."],
    ["4", "Eight hours of sleep → **10% higher**", "Precise figure with no source (hallucination warning sign)", "The paper reports correlations, not this result. Average sleep was about 7 hours 8 minutes."],
    ["5", "Night before the test **mattered most**", "Opposite of the finding", "Sleep the night before a midterm was **not** related to scores; sleep over the previous month was."],
    ["6", "Diekelmann & Born **2015**, *Nature Neuroscience*", "Wrong date and journal", "**2010**, *Nature Reviews Neuroscience*, 11, 114–126."],
    ["7", "REM sleep is where **all** fact-based memories are stored", "Misrepresents the source", "The review links slow-wave sleep mainly with declarative memory, and describes consolidation, not storage, as a tendency."],
    ["8", "Quotation from \"one Harvard sleep researcher\"", "Unattributed quotation", "No named person or source. Never use a quotation you can't find in the original."],
    ["9", "Harrington & Cole (2022), *Journal of Collegiate Sleep and Learning*", "Invented source", "Invented for this exercise. Search for the title: you won't find it."],
    ["10", "\"Sleep at least nine hours before every exam\"", "Inference presented as fact", "No source above recommends this. It's a conclusion, and it contradicts finding 5."]],
    [500, 2700, 2300, 3860]),
  P(""), P("Sources to check: Okano et al. (2019), https://doi.org/10.1038/s41539-019-0055-z · Diekelmann & Born (2010), https://doi.org/10.1038/nrn2762"),
], "Answer key"));

// ================================================================= Ch 3.10 French practice scenarios
await save("ch3.10-french/French practice scenarios - Quebec exchange.docx", doc([
  T("French practice scenarios: summer in Quebec"),
  P("Use one scenario per Gemini Live session. Start by saying the prompt, then talk for about five minutes. Level: beginner (A2)."),
  table([["#", "Situation", "Say this to start Gemini Live", "Useful phrases"],
    ["1", "Meeting the host family at the airport", "Let's practice French. I'm A2. You're my host mother meeting me at Montréal–Trudeau airport. Speak slowly.", "Enchantée. / J'ai fait bon voyage. / Je suis un peu fatiguée."],
    ["2", "Ordering at a café", "You're a server in a café in Quebec City. I want a coffee and something to eat.", "Je voudrais… / C'est combien ? / Pour emporter, s'il vous plaît."],
    ["3", "Asking for directions", "You're a passer-by in Montreal. I'm looking for the metro station.", "Excusez-moi, où est… ? / C'est loin ? / À gauche, à droite, tout droit"],
    ["4", "At the convenience store", "You work at a dépanneur. I need a phone card and some snacks.", "Est-ce que vous avez… ? / Je cherche… / Merci, bonne journée !"],
    ["5", "Talking about my studies", "You're a student at my exchange program. Ask me about my university and my course.", "J'étudie la psychologie. / Je suis en deuxième année. / Ça m'intéresse beaucoup."],
    ["6", "Dinner with the host family", "You're my host father at dinner. Ask me about my family and what I like to eat.", "Ma famille habite à Columbus. / J'adore… / Je n'aime pas trop…"]],
    [400, 2100, 3700, 3160]),
  H1("Quebec words to know"),
  B("**le déjeuner** = breakfast, **le dîner** = lunch, **le souper** = dinner (in France these are different!)"),
  B("**un dépanneur** = a convenience store"),
  B("**magasiner** = to go shopping"),
  B("**une fin de semaine** = a weekend"),
], "French practice"));

// ================================================================= Ch 3.11 school AI policy + AI use log
await save("ch3.11-students/Lincoln High School AI policy (sample).docx", doc([
  T("Lincoln High School: Student Guidelines for Using AI"),
  P("*Fictional sample policy for Google Gemini Visual Bible. Adopted August 2026. Review date: June 2027.*", { color: "777777" }),
  H1("Why we have these guidelines"),
  P("AI tools such as Gemini can help you learn, but only if the learning is still yours. These guidelines explain when you can use AI for schoolwork and how to be honest about it."),
  H1("Three levels of AI use"),
  P("Every assignment shows one of these levels. If it doesn't, ask your teacher before you start."),
  table([["Level", "What it means", "Examples"],
    ["**Level 0: No AI**", "You must not use AI for any part of the task.", "Tests, quizzes, in-class writing, and exams."],
    ["**Level 1: AI to learn and plan**", "You may use AI to understand the topic, plan, or check your work. Everything you submit must be written by you.", "Most homework and projects."],
    ["**Level 2: AI with acknowledgment**", "You may use AI for parts of the work, but you must say exactly how you used it, using the AI use log.", "Some research projects and media assignments."]],
    [2400, 3600, 3360]),
  H1("Always"),
  B("Check facts from AI against your textbook, class notes, or a trustworthy source."),
  B("Only cite sources you have opened and read yourself."),
  B("Keep personal information out of AI tools: no full names, addresses, or photos of other students."),
  H1("Never"),
  B("Submit text an AI wrote as your own work."),
  B("Use AI during a test or exam."),
  B("Use AI to invent sources, quotations, or data."),
  H1("Gemini in Google Classroom"),
  P("Gemini in Classroom is turned on for students in grades 9–12. It can explain your class materials and give hints. Your teacher can see which Gemini features are turned on for each class."),
  H1("If you're not sure"),
  P("Ask your teacher **before** you start. Using AI in a way that isn't allowed is treated the same as other academic dishonesty, as described in the Student Handbook, section 4."),
], "Lincoln High AI guidelines"));
await save("ch3.11-students/AI use log template.docx", doc([
  T("AI use log"),
  P("Keep a short note of how you used AI for each assignment. If your teacher asks, you can explain exactly what you did."),
  table([["Date", "Assignment", "AI tool and feature", "What I used it for", "What I did myself"],
    ["Oct 22, 2026", "PSY201 essay plan", "Gemini, Guided Learning", "Understanding p-values", "Wrote the plan and the essay myself"],
    ["", "", "", "", ""], ["", "", "", "", ""], ["", "", "", "", ""], ["", "", "", "", ""]],
    [1400, 2000, 1900, 2100, 1960]),
  P("The first row is an example. Delete it when you start your own log.", { italics: true, color: "777777", size: 18 }),
], "AI use log"));

// ================================================================= Ch 3.12 family rules + WWI lesson
await save("ch3.12-parents-and-educators/Family AI rules - template and Novak example.docx", doc([
  T("Our family's AI rules"),
  P("Agree on one or two rules for each area together. Review them every few months."),
  table([["Area", "Our rules", "Example: the Novak family"],
    ["**When**\nWhen is AI OK to use, and when isn't it?", "", "Gemini is fine for understanding homework, but not for doing it. No AI in tests."],
    ["**What not to share**\nWhat stays private?", "", "No full names, addresses, school names, photos of friends, or passwords."],
    ["**Check it**\nHow do we check what AI says?", "", "Anything important gets checked in a book, a trusted website, or with a teacher."],
    ["**Talk about it**\nWhat do we do if something goes wrong?", "", "If Gemini says something strange, upsetting, or wrong, tell a parent."]],
    [2600, 3380, 3380]),
  P(""), P("Agreed by: ____________________   Date: ____________   Review on: ____________"),
], "Family AI rules"));
await save("ch3.12-parents-and-educators/Lesson notes - Causes of World War I.docx", doc([
  T("Lesson notes: The causes of World War I"),
  P("Grade 10 World History · Mr. David Osei · Lincoln High School (fictional) · 45-minute lesson", { color: "555555" }),
  H1("Learning goals"),
  B("Explain the long-term causes of World War I using the MAIN framework."),
  B("Describe how the assassination in Sarajevo turned a regional crisis into a European war."),
  B("Judge which cause was most important, using evidence."),
  H1("Long-term causes: MAIN"),
  B("**Militarism**: European powers built up large armies and navies. Britain and Germany competed in a naval arms race, especially over dreadnought battleships."),
  B("**Alliances**: Europe was divided into the Triple Entente (France, Russia, Britain) and the Triple Alliance (Germany, Austria-Hungary, Italy). A conflict involving one country could pull in its allies."),
  B("**Imperialism**: competition for colonies and influence, for example in Africa and the Balkans, increased rivalry."),
  B("**Nationalism**: strong national pride, and the wish of groups such as the South Slavs to have their own state, created tension, especially in the Balkans."),
  H1("The short-term trigger"),
  table([["Date (1914)", "Event"],
    ["June 28", "Archduke Franz Ferdinand, heir to the Austro-Hungarian throne, is assassinated in Sarajevo by Gavrilo Princip, a Bosnian Serb nationalist."],
    ["July 23", "Austria-Hungary sends Serbia an ultimatum with harsh demands."],
    ["July 28", "Austria-Hungary declares war on Serbia."],
    ["August 1", "Germany declares war on Russia, which had begun to mobilize in support of Serbia."],
    ["August 3", "Germany declares war on France."],
    ["August 4", "Germany invades Belgium on its way to France. Britain declares war on Germany."]],
    [2000, 7360]),
  H1("Discussion question"),
  P("Was World War I caused mainly by the alliance system, or would it have happened anyway? Use at least two pieces of evidence."),
  H1("Key vocabulary"),
  B("ultimatum · mobilization · alliance · nationalism · imperialism · militarism · neutrality"),
], "Lesson notes"));

// ================================================================= worksheets (to PDF)
await save("_pdf-src/Biology worksheet - Genetics and Punnett squares.docx", doc([
  T("Biology worksheet: Genetics and Punnett squares"),
  P("Name: ______________________   Period: ____   Lincoln High School · Biology 10"),
  P("In pea plants, the allele for **purple flowers (P)** is dominant over the allele for **white flowers (p)**."),
  H1("Questions"),
  ...N(["What is the phenotype (flower color) of a plant with the genotype **Pp**?",
        "Two heterozygous plants (**Pp × Pp**) are crossed. Draw a Punnett square for the cross.",
        "From question 2, what fraction of the offspring would you expect to have **white** flowers?",
        "A purple-flowered plant (**Pp**) is crossed with a white-flowered plant (**pp**). What percentage of the offspring would you expect to be purple?",
        "A gardener has a purple-flowered plant but doesn't know whether it's **PP** or **Pp**. Describe a cross she could do to find out, and explain what results would tell her."]),
  P(""),
  table([["", "P", "p"], ["P", "", ""], ["p", "", ""]], [1200, 1200, 1200], false),
  P("Use this grid for question 2.", { italics: true, size: 18 }),
], "Biology worksheet"));
await save("_pdf-src/Algebra worksheet - Solving quadratics by factoring.docx", doc([
  T("Algebra worksheet: Solving quadratic equations by factoring"),
  P("Name: ______________________   Period: ____   Lincoln High School · Algebra 2"),
  P("Solve each equation by factoring. Show your work."),
  ...N(["x² + 5x + 6 = 0", "x² − 7x + 12 = 0", "x² + x − 12 = 0", "x² − 9 = 0", "x² − 6x + 9 = 0", "2x² + 7x + 3 = 0"]),
  H1("Challenge"),
  P("A rectangle's length is 3 cm more than its width. Its area is 40 cm². Write a quadratic equation and solve it to find the width."),
], "Algebra worksheet"));
await save("_pdf-src/Worksheet answer keys (for parents and teachers).docx", doc([
  T("Answer keys (for parents and teachers)"),
  H1("Biology: Genetics and Punnett squares"),
  ...N(["Purple (P is dominant).", "Punnett square: PP, Pp, Pp, pp.", "1/4 (one in four) white.", "50% purple (Pp), 50% white (pp).",
        "A test cross with a white plant (pp). If any offspring are white, the plant is Pp. If all offspring are purple (in a large enough sample), it's probably PP."]),
  H1("Algebra: Solving quadratics by factoring"),
  ...N(["(x + 2)(x + 3) = 0 → x = −2 or x = −3", "(x − 3)(x − 4) = 0 → x = 3 or x = 4", "(x + 4)(x − 3) = 0 → x = −4 or x = 3",
        "(x − 3)(x + 3) = 0 → x = 3 or x = −3", "(x − 3)² = 0 → x = 3", "(2x + 1)(x + 3) = 0 → x = −1/2 or x = −3",
        "Challenge: w(w + 3) = 40 → w² + 3w − 40 = 0 → (w + 8)(w − 5) = 0 → width = 5 cm (length 8 cm)."]),
], "Answer keys"));

console.log("docs done");
})();
