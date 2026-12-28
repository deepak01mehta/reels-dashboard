# Instagram Reels Dashboard

A Flask + Pandas dashboard that analyses 89 reels from my own Instagram page
to find what works and what to post next.

## Questions
- Is the page growing?
- Does posting time matter?
- Which topic performs better?
- Do more views mean more shares?

## Key Findings (data till 25 Dec 2026)
| Question | Finding |
|---|---|
| Growth | Median views: Oct 132, Nov 1,600, Dec 1,668 (growth slowed) |
| Topic (Nov-Dec) | Dating 1,760 vs Mindset 430 median views |
| Posting time | Small gap between morning, afternoon and evening |
| Sharing | The most viewed reel did not have the highest share rate |

## Features
- Summary cards
- Month, time slot and topic charts
- Top 10 reels with share rate and save rate

## Tech Stack
Python, Pandas, Flask, Jinja, Chart.js

## Data Cleaning
- Converted publish time from US Pacific to IST
- Removed columns with no analysis value
- Added share rate, save rate, month and hour
- Labelled each reel by topic by hand

## Limitations
Small dataset, only 12 mindset reels in Nov-Dec, no watch time data.

## How to Run
```bash
pip install -r requirements.txt
python app.py
```
Place your Meta Business Suite export at `data/reels.csv`, with English
column names and a `Topic` column.