
import streamlit as st


# Configure the web page
st.set_page_config(
    page_title="Dog Years Converter",
    page_icon="🐾",
    layout="centered"
)


# Conversion function
def convert_dog_years(dog_age):
    if dog_age < 0:
        raise ValueError("Dog age cannot be negative.")

    if dog_age <= 1:
        return dog_age * 15

    elif dog_age <= 2:
        return 15 + (dog_age - 1) * 9

    else:
        return 24 + (dog_age - 2) * 5


# Build the app interface
st.title("🐾 Dog Years Converter")

st.write(
    "Enter your dog's age to estimate its "
    "human-equivalent age."
)

dog_age = st.number_input(
    "How old is your dog (in years)?",
    min_value=0.0,
    max_value=30.0,
    value=1.0,
    step=0.5
)

if st.button("Convert Age", type="primary"):

    human_age = convert_dog_years(dog_age)

    st.success(
        f"Your dog's estimated human-equivalent "
        f"age is {human_age:.1f} years!"
    )

    st.caption(
        "This is a simplified estimate. Actual dog "
        "aging varies with size, breed, and other factors."
    )
