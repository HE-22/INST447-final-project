# UMD Mens Basketball Game Results

INST 447 Final Project, Team 3

## What this is

UMD basketball game results from 2000 to 2025 in one CSV. The umterps.com website only shows one season at a time so we wrote a scraper to pull all of them together.

## Files

- `scrape_games.py` - the scraper
- `data/maryland_mbball_game_results.csv` - 871 games, one row per game

Columns: season, date, home_away, opponent, result, score, location

## How to run

```
pip install playwright pandas
playwright install chromium
python scrape_games.py
```

It will save the CSV to the data folder.

## Team

Dominic Balzano, Hassen Eldadah, Jonathan Mulugeta

INST 447 Spring 2026, University of Maryland
