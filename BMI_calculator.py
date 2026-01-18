import streamlit as st

# ---------- Function (Modular Design) ----------
def calculate_bmi(weight, height):
    if height == 0:
        return None
    return weight / (height * height)


# ---------- Streamlit UI ----------
st.title("BMI Calculator")

st.write("Enter your weight and height to calculate BMI")

weight = st.number_input("Enter Weight (kg)", min_value=1.0, value=50.0)
height = st.number_input("Enter Height (meters)", min_value=0.5, value=1.60)

if st.button("Calculate BMI"):
    bmi = calculate_bmi(weight, height)

    if bmi is None:
        st.error("Height cannot be zero")
    else:
        st.success(f"Your BMI is: {bmi:.2f}")

        if bmi < 18.5:
            st.info("Category: Underweight")
        elif 18.5 <= bmi < 25:
            st.success("Category: Normal weight")
        elif 25 <= bmi < 30:
            st.warning("Category: Overweight")
        else:
            st.error("Category: Obese")
