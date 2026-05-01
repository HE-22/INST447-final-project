# UMD Men's Basketball Historical Dataset

## What this is

UMD basketball goes back over 100 years but if you want more than one season of data you basically have to go page by page on umterps.com and copy it yourself. There's no download button, no API, nothing. For our INST 447 final project we built a scraper that pulls every game result from 2000 to 2025 into one clean CSV you can actually work with.

## The data

`data/maryland_mbball_game_results.csv` — 871 games, one row per game

| column | what it is |
|--------|-----------|
| season | e.g. `2024-25` |
| date | game date (MM/DD/YYYY) |
| home_away | `vs` for home/neutral, `at` for away |
| opponent | opponent name |
| result | `W` or `L` |
| score | final score e.g. `83-61` |
| location | city where the game was played |

`data/maryland_mbball_seasons.csv` — season-level win/loss records (Overall, Conf, Home, Away, Neutral)

## How to run it

You need Python and a few packages:

```
pip install playwright pandas
playwright install chromium
python scrape_games.py
```

The scraper uses Playwright to load each season page (the site needs JavaScript to render) and then pandas reads the table out of the HTML. It loops through every year from 2000 to 2025 and saves everything to `data/`.

## Why we built this

We wanted to look at how the program changed after Maryland moved from the ACC to the Big Ten in 2014. You can't really do that analysis without a multi-season dataset and one didn't exist, so we made one.

## Team

- Dominic Balzano
- Hassen Eldadah  
- Jonathan Mulugeta

INST 447 | Spring 2026 | University of Maryland
