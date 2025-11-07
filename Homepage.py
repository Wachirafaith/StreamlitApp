import streamlit as st
import pandas as pd
import time


@st.dialog("Login Dialog")
def login():
    username = st.text_input("Enter your username:")
    password = st.text_input("Enter your password:")

    if st.button("Login"):
        st.success(f"Welcome back!")


st.title("This is a sample title")
st.header("This is a sample header")
st.subheader("This is a sample subheader")
st.write("Hello world")
st.caption("This is a sample caption")

st.code("""
import streamlit as st

st.title("This is a sample title")
st.header("This is a sample header")
st.subheader("This is a sample subheader")
st.write("Hello world")
st.caption("This is a sample caption")
""")

with st.echo():
    st.write("This is a st.echo() implementation")

st.divider()
st.write("Something")
st.write("-------------------------")

df = pd.read_csv("data.csv")
st.dataframe(df.head())

st.subheader("Editable dataframe")
edited_df = st.data_editor(df)

st.dataframe(edited_df.head())

st.metric("Temperature", "28 °C", "3 °C" )
st.metric("Humidity", "65 %", "-5 %")

submit_button = st.button("Submit")
if submit_button:
    st.write("Button clicked!")

st.write("What was your experience like at Emobilis Technology Training Institute")
emobilis_feedback = st.feedback()


if emobilis_feedback == 1:
    st.write("Thank you for your positive feedback")
elif emobilis_feedback == 0:
    st.write("Thank you for your feedback! We hope to improve next time.")

st.write("Please rate our services form 1 to 5 stars:")
stars_ratings = st.feedback("stars")



if stars_ratings == 0:
    st.write("We will try to improve our services")
elif stars_ratings == 1:
    st.write("Thank you for your feedback!")
elif stars_ratings == 2:
    st.write("Glad you had a good experience")
elif stars_ratings == 3:
    st.write("Wow! We are thrilled you had a good experience")
elif stars_ratings == 4:
    st.write("Awesome! We're overjoyed you had a perfect experience")


terms_checkbox = st.checkbox("I agree to the terms and conditions")
st.toggle("Enable Notifications")

gender = st.radio("Select your gender: ", ["Male", "Female"])

country = st.selectbox("Select your country: ", ["", "Kenya", "Uganda", "Tanzania", "Burundi", "Rwanda"])

py_libraries = st.multiselect("Select the Python Libraries you use:", ["Pandas", "Numpy", "Seaborn", "Tensorflow", "Keras", "Scikit-learn"])

st.write(py_libraries)

cloth_size = st.select_slider("Select the size of your tshirt:", ["XS", "S", "M", "L", "XL", "XXL"])

# number inputs

user_age = st.number_input("Enter your age:", min_value=0, max_value=110, value = 25)

Experience = st.slider("Enter your experience level in years: " , min_value = 0, max_value = 50, value = 1)

Appointment_date = st.date_input("Select the appointment date:" )
Appointment_time = st.time_input("Select the appointment time:" )

# text inputs
full_name = st.text_input("Enter your full name: ")
st.write(f"Hello, {full_name}!")

st.text_area("Describe your experience with Emobilis Technology Training Institute:", height = 150)

upload_photo = st.file_uploader("Upload your profile picture", type =["jpg", "jpeg", "png", "avif", "webp"])
st.write(upload_photo)

profile_photo = st.camera_input("Take a photo that will be used as your profile photo")
if profile_photo:
    st.image(profile_photo)

st.color_picker("Pick your favourite color: ", "#ffffff")

col1, col2, col3 = st.columns(3)
with col1:
    st.write("This is column 1")
with col2:
    st.write("This is column 2")
with col3:
    st.write("This is column 3")

# Dialogue box
# login()

with st.expander("Click to view more details of the contract"):
   favourite_color = st.selectbox("Select your favourite color:", ["red", "green", "blue"])
   st.write(f"You selected: {favourite_color}")

with st.spinner("Loading..."):
    time.sleep(5)
    st.write("Download complete!")

st.balloons()
st.snow()

st.success("Operation Completed successfully")
st.info("This is some information for you")
st.warning("This is a warning message")
try:
    st.writ("This is a write message.")
except Exception as e:
    st.error("An error has occurred")

st.toast("This is a toast notification!", duration=10, icon = "😆")

st.write("I am so happy today :smiley: ")







