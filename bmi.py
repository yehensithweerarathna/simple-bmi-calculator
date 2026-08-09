# Import streamlit library
import streamlit as st

# Browser tab title
st.set_page_config(page_title="bmicalculator")


# Function to calculate BMI
def calculate_bmi(weight,height):
    return round(weight/(height**2),2)

# For the title
st.title("🧑‍⚕️BMI Calculator")
st.divider()

# Gets user inputs
Weight=st.number_input("Enter Weight (kg) :",
                                            min_value=1.0,
                                            max_value=250.0,
                                            step=0.5,
                                            value=50.0)
Height=st.number_input("Enter Height (m)",
                                            min_value=0.5,
                                            max_value=2.5,
                                            step=0.01,
                                            value=1.5)

if st.button("Calculate"):                  # Calculate button
        bmi=calculate_bmi(Weight,Height)
 
    # Display results        
        st.metric(label="BMI value is",value=bmi)

    # check BMI category
        if bmi<18.5:
                st.warning("Underweight")
        elif 18.5<=bmi<25:
                st.success("Normal Weight")
        elif 25<=bmi<30:
                st.warning("Overweight")
        else:
                st.error("Obese")

    
       
