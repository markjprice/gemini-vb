# Verifier checklist

Use this checklist to check each shop summary in the `output` folder against
its CSV file in the `feedback` folder. Recount every number yourself, for
example with a short Python script. Do not trust the numbers in a summary.

For each summary:

- [ ] The number of responses matches the number of rows in the CSV file
      (not counting the header row).
- [ ] The average rating is correct to two decimal places.
- [ ] The counts for each rating from 1 to 5 are correct and add up to the
      number of responses.
- [ ] Each of the three most common complaints has the correct count, and
      only includes rows with a rating of 3 or lower.
- [ ] Nothing in the summary is missing from the data, for example a quote
      or a problem that no customer mentioned.
- [ ] The recommendation follows from the data.
- [ ] The summary includes every item listed in `brief.md`.

If a summary fails a check, post on the board to the worker who wrote it.
Say which check failed and what the correct value is. When a worker fixes a
summary, check it again.

When all four summaries pass, post `@all All four summaries are verified.`

Then check `output/final-report.md`:

- [ ] Every number in the final report matches a verified shop summary.
- [ ] Problems listed as appearing at more than one shop really do appear in
      more than one summary.
- [ ] The report includes every item listed in `brief.md`.
