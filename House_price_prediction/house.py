
# import the library
import pickle
import streamlit as st
import numpy as np
from sklearn.preprocessing import StandardScaler


#laad the pickel file 
model=pickle.load(open(r"C:\Users\91814\OneDrive\Documents\Linear Regression\house_price_model.pkl","rb"))
scaler=pickle.load(open(r"C:\Users\91814\OneDrive\Documents\Linear Regression\scaler.pkl","rb"))


# tiltle for the app
st.title("House Price Prediction App")

# necessary statement
st.write("This is a House Price Predictio App, Please provide nesessary information to get the house price...")

year=st.number_input("Established Year",max_value=3000,min_value=1900,value=1900,step=1)
sqft=st.number_input("Enter Squre feet here.",max_value=10000, min_value=400,value=400,step=50)
bedroom=st.number_input("Bed room",max_value=200,min_value=1,value=1,step=1)
sqftLot=st.number_input("Squre feet lot",max_value=50000,min_value=200,value=200,step=50)
bathroom=st.number_input("BathRoom", max_value=50,min_value=1,value=1,step=1)
floor=st.number_input("choose floor",max_value=30,min_value=1,value=1,step=1)
sqftAbove=st.number_input("Squre feet Above",max_value=50000,min_value=200,value=200,step=50)
condition=st.slider("House condition",0,5)


if st.button("Show Price"):
    sqft_input=np.array([[sqft]])
    floor_input=np.array([[floor]])
    bedroom_input=np.array([[bedroom]])
    bathroom_input=np.array([[bathroom]])
    sqft_lot_input=np.array([[sqftLot]])
    condition_input=np.array([[condition]])
    sqft_above_input=np.array([[sqftAbove]])
    year_input=np.array([[year]])
    
    #chage type
     # Convert inputs to floats
    sqft_input = float(sqft)
    floor_input = float(floor)
    bedroom_input = float(bedroom)
    bathroom_input=float(bathroom)
    sqft_lot_input=float(sqftLot)
    condition_input=float(condition)
    sqft_above_input=float(sqftAbove)
    year_input=float(year)
  
    # take all input to singe array
    input_data = np.array([[sqft_input, floor_input,bedroom_input,bathroom_input,sqft_lot_input,sqft_above_input,condition_input,year_input]])
    scaled_input=scaler.transform(input_data)
 

    prediction=model.predict(scaled_input)
   
   

    
    #success messege
    st.success(f"The price of the house with {sqft} squre feet, {floor} floors, {bedroom} bed rooms is:  ${prediction[0][0]:,.2f}")
    
    # last  messege
    st.write("Thanks for chosing our Apps....") 