import pandas as pd


df = pd.read_csv("ALL_MATCHES.csv")
bowler_name = input("Enter the bowlers name you want to check eco: ")

# Total runs hitted by a batsman to a bowler
batsman_run = df.loc[df["bowler"] == bowler_name , "batsman_run"].sum()

## Total extra runs given by a bowler 
extras_table = df.loc[df["bowler"]==bowler_name].groupby("extras")["extra_runs"].sum()

## runs conceded by bowler which are included in his account
extra_wide_runs = extras_table["wides"]

## total runs given by a bowler with included extras and batsman runs
Total_runs_conceded = batsman_run + extra_wide_runs

## Total balls bowled by a bowler
Total_balls_bowled = df.loc[(df["bowler"]==bowler_name)  ,"bowler" ].count()

## Total extra balls with category
extras_table = df.loc[df["bowler"]==bowler_name].groupby("extras")["extras"].count()

## Total extra balls with wides
extras_wides = extras_table["wides"]

##Net balls bowled by a bowler that are considerd in his account
Balls_bowled_by_baller = (Total_balls_bowled - extras_wides) / 6 

## calculation of economy 
Economy = Total_runs_conceded / Balls_bowled_by_baller
print(Economy)
    










