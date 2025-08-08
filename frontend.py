import streamlit as st
import pandas as pd
import requests
import plotly.express as pl

st.set_page_config(page_title="sales forecast",layout="wide")
st.title("Sales Forecasting")

tab1,tab2,tab3=st.tabs(["Forecasting","Inventory","Sentiment_Analysis"])

with tab1:
    st.header("Future Forecasting")
    prdid=st.text_input("Enter the produt id:")
    submit=st.button("Get the Forecasting")
    if submit:
        res=requests.get(f"http://127.0.0.1:8000/fore/{prdid}")
        if res.status_code==200:
            df=pd.DataFrame(res.json())
            st.success("Data Loaded successfully and waiting for forecasting")

            grp=pl.line(df,x="ds",y="yhat",title="Next 30 days forecasting")
            st.plotly_chart(grp)
            st.write(df)
        else:
            st.error("product id not found")

with tab2:
    st.header("Inventory Details")
    prdid=st.text_input("Enter the product id")
    if (st.button("Give inventory Details")):
        res=requests.get(f"http://127.0.0.1:8000/inventory/{prdid}")
        response=res.json()
        st.write(f"Product Id:{prdid}")
        st.write("Current Quatity:",{response['Current Quatity']})
        st.write("Dailt Average:",{response['Daily Avg']})
        st.write("Reorder Requirement:",{response['Reorder Quantity']})

with tab3:
    st.header("Sentiment Analysis")
    text = st.text_input("Enter the sentence", key="forecast_input_tab3")

    if st.button("Get Sentiment"):
        if text.strip(): 
            res = requests.post("http://127.0.0.1:8000/analysis/", json={"text": text})
            if res.status_code == 200:
                response = res.json()
                st.write("text:", response["text"])
                st.write("Sentiment:", response["Sentiment"])
                st.write("Statement:", response["Statement"])
            else:
                st.error(f"Error {res.status_code}: {res.text}")



















