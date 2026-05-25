import streamlit as st

# Your core logic
def is_leap_year(year):
    if (year % 400 == 0) and (year % 100 == 0):
        return True
    elif (year % 4 == 0) and (year % 100 != 0):
        return True
    else:
        return False

# Creating the Web Interface
st.title(" Leap Year Checker")
st.write("Enter a year below to check if it's a leap year!")

# Input field for the user
user_year = st.number_input("Enter Year:", min_value=1, max_value=9999, value=2026, step=1)

# Button to trigger the check
if st.button("Check Year"):
    if is_leap_year(user_year):
        st.success(f"🎉 Yes! {user_year} is a leap year.")
    else:
        st.error(f"😢 No, {user_year} is not a leap year.")