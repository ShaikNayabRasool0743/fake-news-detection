# Fake News Detection using Machine Learning

## 📌 Project Overview

This project is a Machine Learning-based Fake News Detection System that predicts whether a news article is **Fake** or **Real** using Natural Language Processing (NLP) techniques.

The model is trained on real and fake news datasets and uses text vectorization techniques to classify news articles accurately.

---

## 🚀 Features

* Detects Fake and Real news articles
* Machine Learning-based prediction system
* NLP text preprocessing
* TF-IDF Vectorization
* Trained model saved using Pickle
* User-friendly prediction system
* Manual testing support

---

## 🛠️ Technologies Used

* Python
* Pandas
* NumPy
* Scikit-learn
* NLP
* Jupyter Notebook
* Flask / Streamlit (if applicable)

---

## 📂 Project Structure

```bash
fake-news-detection/
│
├── app.py
├── fake-news-detection.ipynb
├── Fake.csv
├── True.csv
├── manual_testing.csv
├── fake_news.pkl
├── vectorizer.pkl
├── README.md
└── .gitignore
```

---

## 📊 Dataset

The project uses two datasets:

* `Fake.csv` → Contains fake news articles
* `True.csv` → Contains real news articles

---

## ⚙️ Machine Learning Workflow

1. Data Collection
2. Data Cleaning
3. Text Preprocessing
4. Feature Extraction using TF-IDF
5. Model Training
6. Model Evaluation
7. Prediction System
8. Model Deployment

---

## 🧠 Model Used

The project uses Machine Learning algorithms for text classification such as:

* Logistic Regression
* Passive Aggressive Classifier
* Decision Tree
* Random Forest

(Modify according to your actual model)

---

## ▶️ How to Run the Project

### Step 1: Clone Repository

```bash
git clone https://github.com/yourusername/fake-news-detection.git
```

### Step 2: Open Project Folder

```bash
cd fake-news-detection
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Run Application

```bash
python app.py
```

---

## 📈 Future Improvements

* Deep Learning Integration
* Real-time News API
* Advanced NLP Techniques
* Web Deployment
* UI Enhancement
* Multilingual Fake News Detection

---

## 📷 Output Example

Input:

```text
Breaking news article text...
```

Output:

```text
Fake News
```

---

## 👨‍💻 Author

Shaik Rasool

---

## ⭐ Conclusion

This project demonstrates how Machine Learning and NLP can be used to identify misleading or fake news content effectively.
