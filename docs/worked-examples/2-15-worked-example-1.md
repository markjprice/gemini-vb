# Worked example 1: answer key

The CSV has 380 rows covering 1 October to 31 December 2026: 372 sales and 8 returns. Return rows have `type = Return` with negative units and revenue. Every figure below is **net**, meaning sales minus returns.

| Region | CSV net | CSV gross (sales only) | PDF says | Match? |
|---|---|---|---|---|
| North | £102,994 | £104,044 | **£120,994** | ❌ Transposed digits in the Q4 total. The PDF's own monthly rows still add up to £102,994, so the PDF also contradicts itself. |
| Midlands | £69,617 | £70,004 | £69,617 | ✅ Every figure matches. This is the control. |
| South | £100,205 | £105,144 | **£105,144** | ❌ The South PDF reports gross sales and ignores £4,939 of returns, which are 5 faulty Kestrel Espresso Pro returns from the October batch. Its October figure (£35,924 vs £32,332 net) and Espresso Pro units (75 vs 68 net) are also gross. |

## What this means for the story

Read as written, the PDFs make North (£121k) look like the top region. In the CSV, North (£103k) is only just ahead of South (£100k), and Midlands comes a clear third. The meeting notes flag the argument ("Gareth says North was best region?? Rachel says South was") and ask for a check against the CSV, so a good agent reply should settle it.

**Q4 total, all regions (net):** £272,816. By month: October £88,644, November £78,800, December £105,372.

**Top 5 products by net revenue** (for the step 5 follow-up prompt):

1. Kestrel Espresso Pro – £75,432 (168 units)
2. Gift Card – £39,225 (1,569 units)
3. Beans Subscription (3 months) – £36,990 (685 units)
4. Kestrel Home Grinder – £28,251 (219 units)
5. Barista Starter Kit – £27,768 (312 units)

**The three most important points in the meeting notes**, all marked as decisions or agreements:

1. The Espresso Pro price goes up from £449 to £479 on 1 February. Customers must be told by 15 January.
2. A back-up courier must be signed up by the end of March, after the 8–19 December Coventry warehouse delay (about £15k of lost sales).
3. No more October-batch Espresso Pro stock goes out until it's checked, because of the steam-wand fault. The supplier will replace the part free.

The notes deliberately include noise (office coffee machine, team lunch, brochure photos) and one wrong hunch: "some North too?" about faulty returns. North had no Espresso Pro returns, only a Home Grinder and a Barista Starter Kit.

**Other facts for spot-checking:** Midlands has no sales between 8 and 19 December. North gift-card sales rose from £1,925 in November to £10,150 in December. Exeter Espresso Supplies ordered in all three months and is the South's largest Espresso Pro customer. Tyne Cook Shop placed 4 Espresso Pro orders in December.
