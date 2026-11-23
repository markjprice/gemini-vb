const pptxgen = require("pptxgenjs");
const SK = "/root/.claude/skills/synced/a1f3e42d-7f85-44e1-af89-2c6a503dee19_6c93e7d2-6294-4476-8540-c965222f4b25/pptx";
const { applyTheme } = require(SK + "/scripts/apply_theme.js");

const THEME = { name: "Hartwell Insights", headFontFace: "Cambria", bodyFontFace: "Calibri",
  colors: { dk1: "1B2A33", lt1: "FFFFFF", dk2: "16404D", lt2: "EEF3F4", accent1: "1F6F78", accent2: "E39B2D",
            accent3: "7FA7AE", accent4: "B5523B", accent5: "4C5B61", accent6: "A9C5C9", hlink: "1F6F78", folHlink: "4C5B61" } };

(async () => {
  const pres = new pptxgen();
  pres.layout = "LAYOUT_16x9";
  pres.theme = { headFontFace: THEME.headFontFace, bodyFontFace: THEME.bodyFontFace };
  pres.title = "Q3 team results"; pres.author = "Helen Park"; pres.company = "Hartwell &amp; Co";
  const C = pres.SchemeColor;

  pres.defineSlideMaster({ title: "Title", background: { color: THEME.colors.dk2 },
    objects: [{ placeholder: { options: { name: "title", type: "title", x: 0.6, y: 1.6, w: 8.8, h: 1.4, fontSize: 40, bold: true, color: C.background1, valign: "bottom", align: "left" }, text: "" } },
              { placeholder: { options: { name: "body", type: "body", x: 0.6, y: 3.15, w: 8.8, h: 0.9, fontSize: 18, color: C.accent6, align: "left" }, text: "" } }] });
  pres.defineSlideMaster({ title: "Chart", background: { color: THEME.colors.lt1 },
    objects: [{ placeholder: { options: { name: "title", type: "title", x: 0.5, y: 0.3, w: 9, h: 0.9, fontSize: 28, bold: true, color: C.text2, valign: "top", align: "left" }, text: "" } },
              { text: { text: "Hartwell & Co · Insights team · Q3 2026", options: { x: 0.5, y: 5.2, w: 6, h: 0.3, fontSize: 10, color: C.accent5 } } }],
    slideNumber: { x: 9.0, y: 5.2, w: 0.5, h: 0.3, fontSize: 10, color: C.accent5 } });

  const axis = { catAxisLabelColor: "4C5B61", valAxisLabelColor: "4C5B61", catAxisLabelFontFace: "+mn-lt", valAxisLabelFontFace: "+mn-lt",
                 catAxisLabelFontSize: 12, valAxisLabelFontSize: 11, valGridLine: { color: "D9E2E4", size: 0.5 }, catGridLine: { style: "none" },
                 dataLabelFontFace: "+mn-lt", dataLabelFontSize: 11, dataLabelColor: "1B2A33" };
  const stat = (s, big, label, x, y, w, fs = 48) => {
    s.addText(big, { x, y, w, h: 0.9, fontSize: fs, bold: true, color: C.accent1, fontFace: THEME.headFontFace, margin: 0, isTextBox: true, objectName: "stat " + big });
    s.addText(label, { x, y: y + 0.9, w, h: 0.6, fontSize: 14, color: C.text1, margin: 0, isTextBox: true, valign: "top" });
  };

  // 1 title
  let s = pres.addSlide({ masterName: "Title" });
  s.addText("Q3 2026: more demand, same team", { placeholder: "title" });
  s.addText("Insights team results and a request for one analyst · Helen Park · December 3, 2026", { placeholder: "body" });
  s.addNotes("Thanks for the time today. In the next ten minutes I'll show you how demand for analysis has changed this year, what that's doing to our turnaround, and why I'm asking for one extra analyst.");

  // 2 growth
  s = pres.addSlide({ masterName: "Chart" });
  s.addText("Requests grew 40% while the team stayed the same size", { placeholder: "title" });
  s.addChart(pres.charts.BAR, [
    { name: "Q3 2025", labels: ["Ad-hoc reports", "Dashboard changes", "Data extracts", "Forecasts"], values: [250, 125, 171, 64] },
    { name: "Q3 2026", labels: ["Ad-hoc reports", "Dashboard changes", "Data extracts", "Forecasts"], values: [335, 211, 227, 81] }],
    { x: 0.5, y: 1.3, w: 6.2, h: 3.8, barDir: "col", barGapWidthPct: 60, chartColors: ["A9C5C9", "1F6F78"], showValue: true, dataLabelPosition: "outEnd",
      showLegend: true, legendPos: "b", legendFontFace: "+mn-lt", legendFontSize: 12, ...axis, objectName: "chart requests by type",
      altText: "Column chart of requests by type. Q3 2025 to Q3 2026: ad-hoc reports 250 to 335, dashboard changes 125 to 211, data extracts 171 to 227, forecasts 64 to 81." });
  stat(s, "854", "requests in Q3 2026, up from 610", 7.1, 1.5, 2.4);
  stat(s, "4", "analysts, the same as a year ago", 7.1, 3.2, 2.4);
  s.addNotes("This is the headline. We handled 854 requests in Q3, against 610 in the same quarter last year. That's 40% more work. Every type of request grew, and we did it with the same four analysts.");

  // 3 fastest growth
  s = pres.addSlide({ masterName: "Chart" });
  s.addText("Dashboard changes grew fastest, up 69%", { placeholder: "title" });
  s.addChart(pres.charts.BAR, [{ name: "Growth", labels: ["Dashboard changes", "Ad-hoc reports", "Data extracts", "Forecasts"], values: [0.69, 0.34, 0.33, 0.27] }],
    { x: 0.5, y: 1.3, w: 6.2, h: 3.8, barDir: "bar", chartColors: ["E39B2D", "7FA7AE", "7FA7AE", "7FA7AE"], invertedColors: ["E39B2D"], showValue: true, dataLabelPosition: "outEnd",
      dataLabelFormatCode: "0%", valAxisLabelFormatCode: "0%", valAxisMaxVal: 0.8, showLegend: false, ...axis, catAxisOrientation: "maxMin", objectName: "chart growth by type",
      altText: "Bar chart of growth from Q3 2025 to Q3 2026: dashboard changes 69%, ad-hoc reports 34%, data extracts 33%, forecasts 27%." });
  s.addText([{ text: "Why?", options: { bold: true, breakLine: true } },
             { text: "The new sales dashboards launched in May. Each one creates a steady stream of change requests.", options: {} }],
    { x: 7.1, y: 1.6, w: 2.4, h: 2.2, fontSize: 15, color: C.text1, valign: "top", margin: 0, isTextBox: true });
  s.addNotes("Dashboard changes are the fastest-growing kind of request. Most come from the new sales dashboards that launched in May. That demand isn't going away, because every dashboard needs maintaining.");

  // 4 turnaround
  s = pres.addSlide({ masterName: "Chart" });
  s.addText("Turnaround nearly doubled, to 5.9 working days", { placeholder: "title" });
  s.addChart(pres.charts.LINE, [{ name: "Median turnaround (working days)", labels: ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep"], values: [3.4, 3.6, 3.9, 4.1, 4.3, 4.6, 5.0, 5.3, 5.9] }],
    { x: 0.5, y: 1.3, w: 6.2, h: 3.8, chartColors: ["1F6F78"], lineSize: 3, lineDataSymbolSize: 8, showValue: true, dataLabelPosition: "t", dataLabelFormatCode: "0.0",
      valAxisMinVal: 0, valAxisMaxVal: 7, showLegend: false, showValAxisTitle: true, valAxisTitle: "Working days", valAxisTitleFontFace: "+mn-lt", valAxisTitleFontSize: 11, valAxisTitleColor: "4C5B61", ...axis,
      objectName: "chart turnaround", altText: "Line chart of median turnaround in 2026, rising every month from 3.4 working days in January to 5.9 in September." });
  stat(s, "3.2 → 5.9", "working days, September 2025 vs September 2026", 7.0, 1.5, 2.6, 34);
  s.addNotes("The cost of that growth shows up in turnaround. In September last year a typical request took just over three working days. This September it took almost six, and the line is still going up.");

  // 5 backlog
  s = pres.addSlide({ masterName: "Chart" });
  s.addText("The backlog tripled to 37 open requests", { placeholder: "title" });
  s.addChart(pres.charts.BAR, [{ name: "Open at month end", labels: ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep"], values: [14, 16, 19, 21, 24, 27, 30, 33, 37] }],
    { x: 0.5, y: 1.3, w: 6.2, h: 3.8, barDir: "col", chartColors: ["1F6F78"], showValue: true, dataLabelPosition: "outEnd", showLegend: false, ...axis,
      objectName: "chart backlog", altText: "Column chart of open requests at the end of each month in 2026, growing from 14 in January to 37 in September." });
  stat(s, "12 → 37", "open at quarter end, Q3 2025 vs Q3 2026", 7.0, 1.5, 2.6, 34);
  stat(s, "60+", "open requests by March if nothing changes", 7.0, 3.2, 2.6);
  s.addNotes("Because we can't keep up, the backlog grows every month. It was 12 at the end of Q3 last year and 37 this year. If it keeps growing at this rate, we'll pass 60 by March, right after the Q4 forecasting season. Overtime is already at 9% of contracted hours, up from 2%.");

  // 6 ask
  s = pres.addSlide({ masterName: "Chart" });
  s.addText("One more analyst brings workload back to last year's level", { placeholder: "title" });
  s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: 0.5, y: 1.5, w: 4.2, h: 2.8, rectRadius: 0.12, fill: { color: THEME.colors.lt2 }, line: { color: THEME.colors.lt2 }, objectName: "card today" });
  s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: 5.3, y: 1.5, w: 4.2, h: 2.8, rectRadius: 0.12, fill: { color: THEME.colors.accent1 }, line: { color: THEME.colors.accent1 }, objectName: "card with hire" });
  s.addText("Today: 4 analysts", { x: 0.8, y: 1.7, w: 3.6, h: 0.4, fontSize: 16, bold: true, color: C.text2, margin: 0, isTextBox: true });
  s.addText("214", { x: 0.8, y: 2.2, w: 3.6, h: 1.0, fontSize: 60, bold: true, color: C.text2, fontFace: THEME.headFontFace, margin: 0, isTextBox: true });
  s.addText("requests per analyst a quarter", { x: 0.8, y: 3.3, w: 3.6, h: 0.5, fontSize: 14, color: C.text1, margin: 0, isTextBox: true });
  s.addText("With 5 analysts", { x: 5.6, y: 1.7, w: 3.6, h: 0.4, fontSize: 16, bold: true, color: C.background1, margin: 0, isTextBox: true });
  s.addText("171", { x: 5.6, y: 2.2, w: 3.6, h: 1.0, fontSize: 60, bold: true, color: C.background1, fontFace: THEME.headFontFace, margin: 0, isTextBox: true });
  s.addText("close to last year's 153, backlog cleared by end of Q2 2027", { x: 5.6, y: 3.3, w: 3.6, h: 0.8, fontSize: 14, color: C.background1, margin: 0, isTextBox: true, valign: "top" });
  s.addText("The ask: approve one analyst (band B, about $78,000 a year plus benefits), starting in Q1 2027.", { x: 0.5, y: 4.5, w: 9, h: 0.5, fontSize: 16, bold: true, color: C.text1, margin: 0, isTextBox: true });
  s.addNotes("So here's the ask. One more analyst, starting in Q1. That takes us from about 214 requests per analyst back to about 171, close to last year's level, and lets us clear the backlog by the end of Q2. The cost is about 78 thousand dollars a year plus benefits. I'm happy to take questions.");

  const f = "Book2-Samples/Q3 team results.pptx";
  await pres.writeFile({ fileName: f });
  await applyTheme(f, THEME);
  console.log("deck done");
})();
