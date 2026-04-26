# 📰 Fake News Detection App

A Machine Learning project that detects whether a news article is **Real** or **Fake** using Natural Language Processing (NLP), with both a training notebook and a deployed Streamlit web application.

---

## 🚀 Features

* Classifies news into:

  * ✅ Real News
  * ❌ Fake News
  * 🤔 Uncertain (low confidence cases)
* Displays **confidence scores**
* Uses **TF-IDF + Logistic Regression Pipeline**
* Includes:

  * 📓 Notebook for training & testing (`app.ipynb`)
  * 🌐 Streamlit web app (`app.py`)

---

## 🧠 Model Details

* **Algorithm:** Logistic Regression
* **Feature Extraction:** TF-IDF (unigrams + bigrams)
* **Pipeline:** Scikit-learn Pipeline
* **Dataset:** Fake.csv & True.csv

---

## 📁 Project Structure

```id="h8e0rf"
FAKE-NEWS-DETECTION/
│
├── dataset/
│   ├── Fake.csv
│   └── True.csv
│
├── models/
│   └── fake_news_pipeline.pkl
│
├── notebooks/
│   ├── model.ipynb
│   └── app.ipynb   ← Training + testing notebook
│
├── app.py          ← Streamlit web app
├── requirements.txt
├── .gitignore
└── README.md
```

---

## ⚙️ Installation

### 1. Clone the repository

```id="9g7r6t"
git clone <your-repo-link>
cd FAKE-NEWS-DETECTION
```

### 2. Create virtual environment (Python 3.11 recommended)

```id="7v7gpy"
py -3.11 -m venv venv
venv\Scripts\activate
```

### 3. Install dependencies

```id="w0d8qn"
pip install -r requirements.txt
```

---

## ▶️ Run the Project

### 🌐 Option 1: Run Streamlit App (Recommended)

```id="cljpxd"
streamlit run app.py
```

---

### 📓 Option 2: Train & Test Model (Notebook)

```id="p3rntd"
jupyter notebook
```

Open:

```id="vubxk1"
notebooks/app.ipynb
```

Run all cells to:

* Train the model
* Evaluate performance
* Test predictions

---

## 🧪 Example Input

```id="s9a1fy"
The government announced new economic reforms aimed at boosting growth and reducing inflation.
```

---

## ⚠️ Limitations

* Performs best on **full-length news articles**
* May struggle with **short or vague text**
* Dataset contains **stylistic bias (e.g., Reuters vs informal writing)**
* Not a real-time fact-checking system

---

## 💡 Future Improvements

* Improve dataset quality and diversity
* Use advanced NLP models (BERT, Transformers)
* Deploy app online (Streamlit Cloud)
* Add visualization dashboards

---

## 👨‍💻 Author

Aritra Chakraborty
