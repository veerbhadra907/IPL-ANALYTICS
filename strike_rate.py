import pandas as pd

batsman_name = input("Give the batsman name to calcualte the total runs: ")


df = pd.read_csv("ALL_MATCHES.csv")
Total_runs_scored = df.loc[df["batsman"]==batsman_name,"batsman_run"].sum()
Total_balls_faced = df.loc[(df["batsman"] == batsman_name) & 
                            (df["extras"] != "wides") , "batsman"].count()

## Strike rate of batsman
strike_rate = (Total_runs_scored / Total_balls_faced)*100
print(batsman_name + " scored " + str(Total_runs_scored) + " with a strike rate of "+ str(strike_rate))






