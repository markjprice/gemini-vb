# Brief: Autumn 2026 customer feedback review

Larkspur Bikes is a fictional chain of four bike shops in the UK. Between
September and November 2026, each shop collected 30 customer survey
responses. The responses are in the `feedback` folder, one CSV file per shop:

| File | Shop |
|---|---|
| `feedback/feedback-north.csv` | Larkspur Bikes Leeds |
| `feedback/feedback-south.csv` | Larkspur Bikes Brighton |
| `feedback/feedback-east.csv` | Larkspur Bikes Norwich |
| `feedback/feedback-west.csv` | Larkspur Bikes Bristol |

Each file has these columns: `response_id`, `date`, `store`, `product`,
`rating` (1 = very unhappy, 5 = very happy), and `comment`.

## What each shop summary must contain

Save each shop summary as `output/summary-<region>.md`, for example
`output/summary-north.md`. Each summary must include:

1. The number of responses and the average rating, to two decimal places.
2. The number of ratings at each level from 1 to 5.
3. The three most common complaints (ratings of 3 or lower), with how many
   times each appears. Group comments that describe the same problem.
4. The two things customers praise most often.
5. One recommendation for the shop manager, based only on the data.

Every number must be counted from the CSV file, not estimated.

## What the final report must contain

Save the final report as `output/final-report.md`. It must include:

1. A table comparing the four shops: responses, average rating, and the
   biggest problem at each shop.
2. Problems that appear at more than one shop, with a count for each shop.
3. The three actions the company should take first, in priority order.
4. A one-paragraph summary that a busy director could read in 30 seconds.

The final report must use only the numbers in the four shop summaries, after
the verifier has approved them.
