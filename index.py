import plotly.express as px
import pandas as pd

df = pd.read_csv("ALL_MATCHES.csv")

all_bowler_stats = []

for Bowler in df["bowler"].unique():

    ## Economy Calculation -------------------------------------

    batsman_run = df.loc[df["bowler"] == Bowler, "batsman_run"].sum()

    # Total extra runs given by a bowler
    extras_table = (
        df.loc[df["bowler"] == Bowler]
        .groupby("extras")["extra_runs"]
        .sum()
    )

    # Runs conceded through wides
    extra_wide_runs = extras_table.get("wides", 0)

    # Total runs conceded
    Total_runs_conceded = batsman_run + extra_wide_runs

    # Total balls bowled
    Total_balls_bowled = df.loc[
        df["bowler"] == Bowler,
        "bowler"
    ].count()

    # Count of extra balls
    extras_table = (
        df.loc[df["bowler"] == Bowler]
        .groupby("extras")["extras"]
        .count()
    )

    # Total wides bowled
    extras_wides = extras_table.get("wides", 0)

    # Legal overs bowled
    Balls_bowled_by_baller = (Total_balls_bowled - extras_wides) / 6

    # Economy
    Economy = Total_runs_conceded / Balls_bowled_by_baller

    ## Wickets -------------------------------------

    Total_wickets = df.loc[
        (df["bowler"] == Bowler) &
        (df["elimination_kind"] != "run out"),
        "player_out"
    ].count()

    ## Store values

    all_bowler_stats.append({
        "bowler": Bowler,
        "Economy": round(Economy, 2),
        "wickets": Total_wickets
    })

all_bowler_stats = pd.DataFrame(all_bowler_stats)

print(all_bowler_stats)




