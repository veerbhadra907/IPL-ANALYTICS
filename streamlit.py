import streamlit as st
import pandas as pd
import requests

## chapter 1 -----------------------------------------------------------
# st.title("Cricket Dashboard")
# st.subheader("Brewd with streamlit")
# st.text ("Welcome to my first interactive Dashboard")
# st.write("Choosse the batsman u want")

# batsman = st.selectbox("Select the batsman u want to see stats: ",["Virat Kohli", "Ms Dhoni", "Shubman Gill","Rohit sharma"])
# st.write(f"U selected {batsman} ,  Great , let me bring u his stats")
# st.success("The stats have been brought")

## chapter 2 -----------------------------------------------------------

# st.title("chai maker app")
# if st.button("make chai"):
#     st.success("Your chai is being brewed")

# add_masala = st.checkbox("Add Masala")

# if add_masala:
#     st.write("Masala is being added")

# tea_type = st.radio("pick urs chai base: ",["milk","water","honey"])
# st.write(f"Selected base {tea_type}")

# flavors = st.selectbox("Select ur addons for flavors: ", ["ginger","honey","kesar"]) 
# st.write(f"You have selected {flavors} for addons")

# sugar = st.slider("Sugar cubes", 0,5, 2)

# cups = st.number_input("how many Cups: ", min_value = 1 , max_value = 10 ,step =1)
# st.write(f"U choosed {cups} cups of Tea")
  
# name = st.text_input("Enter Your Name")
# if name:
#     st.write(f"Welcome {name} , Whats your mood today , what will you drink")

# dob = st.date_input("Select Your date of birth ")


##  chapter 3 -------------------------------------------------------------------------

# st.title("Chai taste poll")

# col1 , col2 = st.columns(2)

# with col1:
#     st.header("Masala Chai")
#     vote1 = st.button("vote for masala chai")
    

# with col2:
#     st.header("Adrak Chai")
#     vote2 = st.button("vote for adrak chai")
    

# if vote1:
#     st.image("https://www.livingchirpy.com/wp-content/uploads/2025/07/masalachairecipe.01.jpg",width = 200)
#     st.success("Thanks for voting masala chai")
    
# else:
#     st.image("https://static.toiimg.com/thumb/87098868.cms?imgsize=108058&width=800&height=800" ,width = 200)
#     st.success("Thanks for voting adrak chai")
    
# name = st.sidebar.text_input("Enter Your Name")
# tea = st.sidebar.selectbox("Choose your chai",["masala","kesar","adrak"])
# st.write(f"Welcome {name} , your {tea} chai is getting ready")

# with st.expander("show the chai making instructions"):
#     st.write("""
#     1. Boil water with tea leaves
#     2. Add milk with and spices
#     3. Surve in cup        
#            """)

## chapter 4 Talking with data -----------------------------------------------------------

# st.title("Cricket Analysis Dashboard")
# file = st.file_uploader("Upload Your csv file ", type =["csv"])

# if file:
#    df =  pd.read_csv(file)
#    st.subheader("Data preview")
#    st.dataframe(df)

# if file:
#    st.subheader("summary Stats")
#    batsman = df["batsman_run"]
#    st.write(batsman.describe())

# if file:
#    batsman_name = df['batsman'].unique()
#    selected_batsman = st.selectbox("filter by batsman name",batsman_name)
#    filterd_names = df[df["batsman"] == selected_batsman]
#    st.dataframe(filterd_names)
   





