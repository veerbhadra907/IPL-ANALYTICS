import pandas as pd
import plotly.express as px

df = pd.read_csv("RCB vs SH 2021-04-14.csv")

# # highest run scored by seeing bar graph
# df["batsman_runs"] = df.groupby("batsman")["batsman_run"].sum()
# fig = px.bar(df , x = "batsman", y = "batsman_run")
# fig.show()

## higest strike rate batsman
df["ball_faced"] = df.groupby("batsman")["batsman"].count()

print(df)
 