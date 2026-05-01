# Dataset Schema

## maryland_mbball_game_results.csv

One row per game.

| column | type | description | example |
|--------|------|-------------|---------|
| season | string | Academic year season | `2024-25` |
| date | string | Game date MM/DD/YYYY | `11/04/2024` |
| home_away | string | `vs` = home or neutral site, `at` = away | `vs` |
| opponent | string | Opponent team name | `Michigan State` |
| result | string | `W` = win, `L` = loss | `W` |
| score | string | Final score (Maryland-Opponent) | `83-61` |
| location | string | City and state where game was played | `College Park, MD` |

## maryland_mbball_seasons.csv

One row per season, win/loss splits by category.

| column | type | description |
|--------|------|-------------|
| Season | string | e.g. `2024-25` |
| Overall_W | int | Total wins |
| Overall_L | int | Total losses |
| Overall_Record | string | e.g. `12-21` |
| Conf_W | int | Conference wins |
| Conf_L | int | Conference losses |
| Conf_Record | string | Conference record |
| Home_W | int | Home wins |
| Home_L | int | Home losses |
| Home_Record | string | Home record |
| Away_W | int | Away wins |
| Away_L | int | Away losses |
| Away_Record | string | Away record |
| Neutral_W | int | Neutral site wins |
| Neutral_L | int | Neutral site losses |
| Neutral_Record | string | Neutral record |
