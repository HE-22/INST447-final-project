import pandas as pd
from playwright.sync_api import sync_playwright
import io

# I want to get Maryland basketball game results from 2000 to 2025
# The website has a print page for each season that has a clean table

all_games = []

p = sync_playwright().start()
browser = p.chromium.launch(headless=True)
page = browser.new_page()

for year in range(2000, 2026):
    # build the season string like 2024-25
    next_year = str(year + 1)[-2:]
    season = str(year) + "-" + next_year

    url = "https://umterps.com/sports/mens-basketball/results/print/" + season + "/overall"
    print("getting " + season)

    page.goto(url)
    page.wait_for_load_state("networkidle")

    html = page.content()

    # pandas can find the table in the html for us
    tables = pd.read_html(io.StringIO(html))

    if len(tables) > 0:
        df = tables[0]
        df.columns = ["date", "home_away", "opponent", "result", "score", "location"]

        # only keep rows that are actual games (W or L)
        df = df[df["result"] == "W"].append(df[df["result"] == "L"])
        df["season"] = season

        all_games.append(df)
        print("found " + str(len(df)) + " games")

browser.close()
p.stop()

# combine everything into one big dataframe
final_df = pd.concat(all_games)
final_df = final_df.reset_index(drop=True)

print(final_df.head(10))
print("total games: " + str(len(final_df)))

final_df.to_csv("data/maryland_mbball_game_results.csv", index=False)
print("saved to csv")
