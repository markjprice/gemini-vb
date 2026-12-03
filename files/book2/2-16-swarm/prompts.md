# Prompts for Chapter 2.16

Copy and paste these prompts into Google Antigravity. Type `/swarm` and
press **Tab** first, then paste the prompt for the swarm.

## Prompt 1: Start the feedback review swarm

```
Review the customer feedback for Larkspur Bikes in this folder. Read
brief.md first: it says what each shop summary and the final report must
contain.

Add one worker per CSV file in the feedback folder, named @north, @south,
@east, and @west. Each worker owns only its own summary file in the output
folder and must not edit any other file.

Add a @verifier that checks every summary using verifier-checklist.md and
recounts every number with a script. Workers must fix anything the
verifier reports.

When the verifier has approved all four summaries, add an @editor worker
that writes output/final-report.md from the four summaries. The verifier
then checks the final report.

Do not change any file in the feedback folder.
```

## Prompt 2: Change the priority while the swarm is running

Type this in the coordinator conversation, not on the board:

```
The director is most worried about online sales. Ask @editor to put
problems with online orders and the booking app at the top of the final
report's priority list, if the data supports it.
```

## Prompt 3: Send a private message to one worker

Open the @south worker's conversation from the **Members** tab, and then
type:

```
In your summary, also say how many of the complaints are about e-bikes.
```

## Prompt 4: Parallel investigation (read-only)

Use this prompt in a new conversation for the second example in the
chapter:

```
I'm deciding whether Larkspur Bikes should open a fifth shop. Using only
the CSV files in the feedback folder, investigate three questions in
parallel, one read-only worker per question:

@products: Which products get the lowest ratings at every shop?
@timing: Do ratings get better or worse from September to November?
@common: Which problems appear at all four shops, so a new shop would
probably have them too?

Workers must not create or change any files. Each worker posts its answer
on the board with the numbers that support it. Then rank the three
findings by how much they should affect the decision.
```

## Prompt 5: Tidy up

```
The review is finished. Remove all the workers.
```
