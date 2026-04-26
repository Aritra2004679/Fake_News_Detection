import streamlit as st
import joblib
import re
import string

# Load pipeline model
model = joblib.load('models/fake_news_pipeline.pkl')

# Text cleaning function
def clean_text(text):
    text = str(text).lower()
    text = re.sub(r'\(reuters\)', '', text)
    text = re.sub(r'^[A-Z\s]+\(\w+\)\s*-\s*', '', text)
    text = re.sub(r'https?://\S+|www\.\S+', '', text)
    text = re.sub(r'<.*?>+', '', text)
    text = re.sub(r'\[.*?\]', '', text)
    text = re.sub(r'\w*\d\w*', '', text)
    text = re.sub(r'[%s]' % re.escape(string.punctuation), ' ', text)
    text = re.sub(r'\W', ' ', text)
    text = re.sub(r'\n', ' ', text)
    text = re.sub(r'\s+', ' ', text).strip()
    return text

# Prediction function
def predict_news(text):
    cleaned = clean_text(text)
    prob = model.predict_proba([cleaned])[0]

    real_prob = prob[1]
    fake_prob = prob[0]

    if real_prob >= 0.6:
        return "Real News ✅", real_prob, fake_prob
    elif fake_prob >= 0.6:
        return "Fake News ❌", real_prob, fake_prob
    else:
        return "Uncertain 🤔", real_prob, fake_prob

# Streamlit UI
st.set_page_config(page_title="Fake News Detector", page_icon="📰")

st.title("📰 Fake News Detection App")
st.write("Check whether a news article is Real or Fake with confidence.")

# Input box
user_input = st.text_area(
    "Enter News Text Here:",
    height=200,
    placeholder="Type or paste a news article here..."
)

# Predict button
if st.button("Predict"):
    if user_input.strip() == "":
        st.warning("⚠️ Please enter some text.")
    else:
        label, real_prob, fake_prob = predict_news(user_input)

        st.subheader("Prediction:")
        
        if "Real" in label:
            st.success(label)
        elif "Fake" in label:
            st.error(label)
        else:
            st.info(label)

        st.subheader("Confidence Scores:")
        st.write(f"🟢 Real: {real_prob:.2f}")
        st.write(f"🔴 Fake: {fake_prob:.2f}")

        # Progress bars
        st.progress(int(max(real_prob, fake_prob) * 100))