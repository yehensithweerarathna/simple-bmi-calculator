import streamlit as st
def calculate_bmi(weight,height):
    return round(weight/(height**2),2)

with st.container(border=True):
    st.title("👨‍⚕️ BMI Calculator")
    st.caption("Calculate your Body Mass Index quickly and easily.")
    st.divider()

Weight=st.number_input("Enter Weight (kg) :",
                                            min_value=1.0,
                                            max_value=250.0,
                                            step=0.5,
                                            value=60.0)
Height=st.number_input("Enter Height (m)",
                                            min_value=0.5,
                                            max_value=2.5,
                                            step=0.01,
                                            value=1.5)
if st.button("Calculate"):
        bmi=calculate_bmi(Weight,Height)
        st.write(f"BMI is : {bmi}")

        if bmi<18.5:
                st.warning("Underweight")
        elif 18.5<=bmi<25:
                st.success("Normal Weight")
        elif 25<=bmi<30:
                st.warning("Overweight")
        else:
                st.error("Obese")

    
       
