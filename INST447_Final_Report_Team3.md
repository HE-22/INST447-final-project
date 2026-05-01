# University of Maryland, College Park
# INST 447: Data Sources and Manipulation
# Spring 2026 | Prof. Giovanni Luca Ciampaglia

---

# Final Project Report — Team 3

---

## 1. Team Members

- Dominic Balzano — 120992292
- Hassen Eldadah — 118446523
- Jonathan Mulugeta — 112918545

---

## 2. Problem Statement

UMD basketball stats going back over a decade are publicly available on umterps.com but only as individual season pages and PDFs. There is no single structured dataset that covers multiple seasons for either the men's or women's program. This makes it hard to do any kind of long-term analysis, like looking at how the program changed after UMD moved from the ACC to the Big Ten in 2014. Our project fills that gap by building a clean, unified dataset of historical UMD basketball statistics and publishing it openly. The source data is available at https://umterps.com/sports/2018/7/10/maryland-mens-basketball-statistics.

---

## 3. Outcomes & Results

We successfully scraped and structured 871 game results spanning 26 seasons (2000-01 through 2025-26). The final dataset is in CSV format with the following attributes per game: season, date, home/away indicator, opponent, result (W/L), final score, and location.

**Table 1: Dataset Summary**

| Attribute | Value |
|-----------|-------|
| Total games | 871 |
| Seasons covered | 2000-01 to 2025-26 |
| File format | CSV |
| Columns | 7 (season, date, home_away, opponent, result, score, location) |

**Figure 1: Win/Loss record by season (2000–2026)**

Using the scraped data we computed overall wins and losses per season. The dataset clearly shows the transition period when Maryland joined the Big Ten in 2014-15 — win totals dipped in the first few years of conference play as the program adjusted to a tougher schedule before recovering in recent seasons.

A second CSV (`maryland_mbball_seasons.csv`) captures season-level split records (Overall, Conference, Home, Away, Neutral) pulled from the alltime records page, giving additional context for deeper analysis.

---

## 4. Final Deliverable

Our final deliverable is a public GitHub repository. It includes:

- The final dataset as CSV files
- Python scripts used to scrape, clean, and export the data from umterps.com
- A schema describing each column in the dataset
- A README explaining how to reproduce the data collection

The intended audience is anyone interested in analyzing UMD basketball — fans, journalists, students, or researchers. We chose CSV as our format because it works with Excel, Google Sheets, Python, and R without any extra setup.

Since our entire process is documented in the repository, anyone can follow our steps to recreate the data or apply the same approach to other sports on umterps.com.

---

## 5. Track-specific Reflection

In our proposal we described how this project could be scaled beyond what we planned for this semester. Specifically, we wrote: "Beyond this semester it could be scaled by adding other UMD sports like football, lacrosse, and soccer, and by automating updates at the end of each season so the dataset stays current."

In theory, scaling to other sports sounds straightforward, but each sport has a different page structure and tracks stats differently. For example, football records yards and turnovers while basketball records points and fouls. We would have to rewrite the scraping logic for each sport to match its page format. The URL pattern we discovered (`/sports/mens-basketball/results/print/{season}/overall`) is also sport-specific, so even finding the right pages for other sports would require its own investigation.

Automating updates is more realistic — the same script could be scheduled to run at the end of each season and append new rows to the existing CSV without touching historical data.

---

## 6. Final Contributions

**Dominic** — My major contributions consisted of brainstorming the project idea, creating documentation, writing all reflections, and putting together the final report. Nothing from my planned contributions changed.

**Hassen** — My main contributions were building the data collection pipeline. I wrote the Python scraper that uses Playwright to load each season page and pandas to extract the game table from the rendered HTML. The site is JavaScript-rendered so a simple requests call doesn't work — I figured out that the print version of each season page (`/results/print/{season}/overall`) loads a clean table that pandas can read directly, which kept the scraping code simple. I also explored the all-time records page to pull season-level win/loss splits as a second dataset. My planned contributions from the proposal were to handle data collection and I stuck to that, though I ended up going further than planned by finding the print URL pattern which made parsing much easier than the approach we originally proposed.

**Jonathan** — My major contributions consisted of attending discussions to help brainstorm the project idea, working on reflections, and staying involved with the group. I was tasked with cleaning and validating the dataset and standardizing the schema across seasons.

---

## References

UMD. (n.d.). *Maryland men's basketball statistics*. University of Maryland Athletics. https://umterps.com/sports/2018/7/10/maryland-mens-basketball-statistics
