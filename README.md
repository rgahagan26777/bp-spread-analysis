# BP Bid–Ask Spread Analysis

## Project question

How did BP’s average quoted bid–ask spread, measured in basis points, vary by hour of the trading day in August 2007?

This project uses Python and pandas to inspect BP quote data, calculate spreads and compare hourly averages.

## Data source

The data was exported from the BP order-book data in `stk_aug07.mat`, supplied in my Computational Market Microstructure class.

The CSV contains 2,222 observations across 22 trading days in August 2007, with three columns:

- `time` — the date and time of each observation.
- `best_bid` — the highest quoted buying price.
- `best_ask` — the lowest quoted selling price.

Prices retain their original units. Spreads are calculated in basis points relative to the mid-price.

## Files

- `Copy_of_bp_pread_analysis.ipynb` — the notebook containing data checks, calculations, the hourly summary, chart and discussion.
- `BP_quotes_august_2007.csv` — the dataset.
- `functions.py` — functions for calculating the mid-price and spread in basis points.
- `test_functions.py` — three pytest tests, including an equal bid and ask edge case.
- `README.md` — the project overview and instructions.

## Main finding

BP’s average quoted spread was widest during the 08:00 hour at 10.10 basis points and narrowest during the 10:00 hour at 9.37 basis points, a difference of approximately 0.73 basis points. These results describe the BP stock during one month.

## How to run

The analysis uses Python, pandas and Matplotlib. The tests also require pytest.

1. Download the repository files.
2. Open the notebook in Google Colab.
3. Upload the CSV, `functions.py` and `test_functions.py` to the Colab session.
4. Run the notebook cells in order.

## Testing

Run this command in a notebook code cell:

```python
!python -m pytest test_functions.py -v
