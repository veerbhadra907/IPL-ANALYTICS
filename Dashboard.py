import pandas as pd
import streamlit as st
import os
import plotly.express  as px

## Page Title ------------------------------------------------------------------------------
st.set_page_config(page_title = "IPL ANALYTICS" , page_icon =":bat_chart:" , layout ="wide")
st.title(":bar_chart: :orange[IPL Cricket Analysis]" , text_alignment="left")
st.markdown('<style>div.block-container{padding-top:2rem;}</style>',  unsafe_allow_html=True )

## File Uploading Logic -------------------------------------------------------------------
file = st.file_uploader("Upload your data set",type = ["csv","json"])

if file is not None:
    filename = file.name
    df = pd.read_csv(filename , encoding = "ISO-8859-1")
else:
    df = pd.read_csv("ALL_MATCHES.csv")



## Side bar For BATSMAN ---------------------------------------------------------------------
st.sidebar.header("Choose Your filter: ")
player_type = st.sidebar.selectbox("Select Batsman OR Bowler" , ["BATSMAN","BOWLER"])

if player_type == "BATSMAN":


    Batsman = st.sidebar.selectbox("Batsman name : " , df["batsman"].unique())
    if Batsman:
    
        Total_runs = df.loc[df["batsman"] == Batsman,"batsman_run"].sum()
        Total_balls_faced = df.loc[(df["batsman"] == Batsman) & 
                                    (df["extras"] != "wides") , "batsman"].count()
        strike_rate = (Total_runs / Total_balls_faced)*100
        dismissles = df.loc[df["player_out"] == Batsman, "player_out"].count()
        avg = Total_runs / dismissles

        match_runs = df.groupby(["match_name","batsman"])["batsman_run"].sum().reset_index()

        fifties = match_runs[(match_runs["batsman_run"] >= 50) & 
                            (match_runs["batsman_run"] < 100)] 
        fifties_count = fifties.groupby("batsman").size().reset_index(name = "fifties")

        hundreds = match_runs[match_runs["batsman_run"] >= 100]
        hundreds_count = hundreds.groupby("batsman").size().reset_index(name = "hundreds")

        batsman_fifties_count = fifties_count.loc[fifties_count["batsman"] == Batsman,"fifties"].sum()
        batsman_hundreds_count = hundreds_count.loc[hundreds_count["batsman"] == Batsman,"hundreds"].sum()

        ## KPIs For Batsmann -----------------------------------------------------------------------------------------
        col1,col2,col3,col4 = st.columns(4)
        col1.metric("Total Runs Scored",f"{Total_runs: }")
        col2.metric("Strike rate ",f"{strike_rate:.2f}")
        col3.metric("Avgerage",f"{avg:.2f}")
        col4.metric("50s / 100s" , f"{batsman_fifties_count} / {batsman_hundreds_count}")
    else:
        st.write("Choose a batsman")

    runs_stats =  df.groupby(["batsman","dates"])["batsman_run"].sum().reset_index()
    runs_stats = runs_stats[runs_stats["batsman"] == Batsman]

    col1,col2 = st.columns(2)

    ## Bar Plot of batsman ----------------------------------------------------------------

    with col1:
        st.subheader("Runs Scored")
        fig = px.bar(runs_stats, x = "dates" , y = "batsman_run")
        st.plotly_chart(fig, use_container_width=True)

    batter_df = df[df["batsman"] == Batsman]
    batter_df =  batter_df.groupby("batsman_run").size().reset_index(name='count')

    ## Pie chart of runs_type percentage --------------------------------------------------------------------

    with col2:
        st.subheader("Run Percentage")
        fig = px.pie(batter_df,values="count", names="batsman_run")
        st.plotly_chart(fig, use_container_width=True)

## Side Bar for Bowler ----------------------------------------------------------------------------
elif player_type == "BOWLER":
    
    Bowler = st.sidebar.selectbox("Bowler name : " , df["bowler"].unique())
    if Bowler:

        ## Total wickets logic -------------------------------------------------------

        Total_wickets = df.loc[(df["bowler"] == Bowler) &
                        (df["elimination_kind"] != "run out"),"player_out"].count()
        
        ## Economy Calculation logic-------------------------------------
    
        batsman_run = df.loc[df["bowler"] == Bowler , "batsman_run"].sum()
        ## Total extra runs given by a bowler 
        extras_table = df.loc[df["bowler"]==Bowler].groupby("extras")["extra_runs"].sum()
        ## runs conceded by bowler which are included in his account
        extra_wide_runs = extras_table["wides"]
        ## total runs given by a bowler with included extras and batsman runs
        Total_runs_conceded = batsman_run + extra_wide_runs
        ## Total balls bowled by a bowler
        Total_balls_bowled = df.loc[(df["bowler"]==Bowler)  ,"bowler" ].count()
        ## Total extra balls with category
        extras_table = df.loc[df["bowler"]==Bowler].groupby("extras")["extras"].count()
        ## Total extra balls with wides
        extras_wides = extras_table["wides"]
        ##Net balls bowled by a bowler that are considerd in his account
        Balls_bowled_by_baller = (Total_balls_bowled - extras_wides) / 6 
        ## calculation of economy
        Economy = Total_runs_conceded / Balls_bowled_by_baller

        ## Dot balls calculating logic -------------------------------------------

        dot_ball_table = df.loc[df["total_runs"] == 0, ["bowler"] ]
        dot_balls = dot_ball_table[dot_ball_table["bowler"] == Bowler].count().sum()
        dot_ball_percenatge = dot_balls / Total_balls_bowled * 100



    ## KPIs For Bowler ------------------------------------------------------------------------------

        col1,col2,col3  = st.columns(3)
        col1.metric("Total Wickets" ,f"{Total_wickets}")
        col2.metric("Economy",f"{Economy:.2f}")
        col3.metric("Dot Ball / Dot ball % ",f"{dot_balls} / {dot_ball_percenatge:.2f}  ")
        
    
    ## Plots for bowler --------------------------------------------------------------------------------
        
        col1 , col2 = st.columns(2)
        bowler_stats = pd.DataFrame({"bowler":[Bowler],
                                     "wickets":[Total_wickets],
                                     "Economy":[Economy],
                                     "dot_balls":[dot_balls],
                                     "dot_ball % ":[dot_ball_percenatge]})
        
        ## Scatter plot of Wickets vs Economy --------------------------------------------------------- 
        all_bowler_stats = []

        for bowler in df["bowler"].unique():

            ## Economy Calculation -------------------------------------

            batsman_run = df.loc[df["bowler"] == bowler, "batsman_run"].sum()

            # Total extra runs given by a bowler
            extras_table = (
                df.loc[df["bowler"] == bowler]
                .groupby("extras")["extra_runs"]
                .sum()
            )

            # Runs conceded through wides
            extra_wide_runs = extras_table.get("wides", 0)

            # Total runs conceded
            Total_runs_conceded = batsman_run + extra_wide_runs

            # Total balls bowled
            Total_balls_bowled = df.loc[
                df["bowler"] == bowler,
                "bowler"
            ].count()

            # Count of extra balls
            extras_table = (
                df.loc[df["bowler"] == bowler]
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
                (df["bowler"] == bowler) &
                (df["elimination_kind"] != "run out"),
                "player_out"
            ].count()

            ## Store values

            all_bowler_stats.append({
                "bowler": bowler,
                "Economy": round(Economy, 2),
                "wickets": Total_wickets
            })

        all_bowler_stats = pd.DataFrame(all_bowler_stats)

        with col1:
            st.subheader("Wickets vs Economy")
            fig = px.scatter(all_bowler_stats ,x = "Economy" , y = "wickets" ,color="wickets", hover_name = "bowler")
            

            selected_bowler = all_bowler_stats[ all_bowler_stats["bowler"] == Bowler ]
            fig.add_scatter(
             x=selected_bowler["Economy"],
             y=selected_bowler["wickets"],
             mode="markers",
             marker=dict(
             size=6,
             color="red",
            symbol="circle"
             ),   
             name=Bowler
             )
            st.plotly_chart(fig, use_container_width=True)
             
                

        ## Bar plot of wickets in each m
        with col2:
            wickets_per_match = df.groupby(["match_name","bowler"])["elimination_kind"].count().reset_index()
            wickets_per_match = wickets_per_match[wickets_per_match["bowler"] == Bowler]

            st.subheader("Wickets Per Match")
            fig = px.bar(wickets_per_match , x = "match_name" , y = "elimination_kind")
            st.plotly_chart(fig, use_container_width=True)
        
    else:
        st.write("Choose a Bowler")




