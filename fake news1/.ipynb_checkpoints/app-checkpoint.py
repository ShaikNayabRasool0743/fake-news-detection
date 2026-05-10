import streamlit as st
import pickle
import re
import string

# Load the trained model and vectorizer
model = pickle.load(open('fake_news.pkl', 'rb'))
vectorization = pickle.load(open('vectorizer.pkl', 'rb'))

# Define the text preprocessing function
def wordopt(text):
    text = text.lower()
    text = re.sub('\[.*?\]', '', text)
    text = re.sub("\\W", " ", text)
    text = re.sub('https?://\S+|www\.\S+', '', text)
    text = re.sub('<.*?>+', '', text)
    text = re.sub('[%s]' % re.escape(string.punctuation), '', text)
    text = re.sub('\n', '', text)
    text = re.sub('\w*\d\w*', '', text)    
    return text

# App title and description
def set_bg():
    st.markdown(
        f"""
        <style>
        .stApp {{
            background-image: url("https://images.unsplash.com/photo-1508780709619-79562169bc64");
            background-size: cover;
            background-position: center;
            background-repeat: no-repeat;
        }}
        </style>
        """,
        unsafe_allow_html=True
    )

set_bg()
st.title("Fake News Detection")
st.write("Enter a news article to determine whether it's real or fake.")

# Text input for the user
user_input = st.text_area("Enter News Article Text:", height=200)

# Prediction button
if st.button("Predict"):
    if user_input:
        # Preprocess the input text
        processed_input = wordopt(user_input)
        transformed_input = vectorization.transform([processed_input])
        
        # Predict using the model
        prediction = model.predict(transformed_input)
        
        # Display the result
        if prediction[0] == 1:
            st.success("The news article is *Real*.")
        else:
            st.error("The news article is *Fake*.")
    else:
        st.warning("Please enter the news article text to predict.")