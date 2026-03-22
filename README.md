# 📱 Fake SMS Detector

A Machine Learning based web application that detects whether a given SMS message is **Spam (Fake)** or **Real (Legitimate)** using Natural Language Processing (NLP).

---

## 🚀 Features

* Detects spam / fake SMS messages
* Classifies messages as:

  * ⚠️ Spam Message
  * ✅ Real Message
* Simple and clean web interface
* Black & white professional UI
* Fast prediction using trained ML model

---

## 🛠️ Tech Stack

* **Python**
* **Flask**
* **Scikit-learn**
* **Pandas**
* **HTML**
* **CSS**

---

## 📂 Project Structure

```
fake_sms_detector
│
├── app.py
├── train_model.py
├── spam.csv
│
├── model
│   ├── model.pkl
│   └── vectorizer.pkl
│
├── templates
│   └── index.html
│
└── static
    └── style.css
```

---

## ⚙️ Installation & Setup

1. Clone the repository:

```
git clone https://github.com/kavinilavuRavi/spam-detector.git
cd fake-sms-detector
```

2. Install dependencies:

```
pip install flask pandas scikit-learn
```

3. Train the model:

```
python train_model.py
```

4. Run the application:

```
python app.py
```

5. Open in browser:

```
http://127.0.0.1:5000
```

---

## 🧪 Example Inputs

### Spam Message

```
Congratulations! You have won ₹50,000. Click the link to claim now.
```

### Real Message

```
Hey, are we meeting tomorrow for the project discussion?
```

---

## 📊 How It Works

* The dataset is preprocessed using NLP techniques
* Text is converted into numerical vectors using **CountVectorizer**
* A **Naive Bayes model** is trained on the dataset
* The model predicts whether a message is spam or not

---

## 💼 Resume Description

Developed a machine learning-based web application using Flask and Scikit-learn to classify SMS messages as spam or legitimate using NLP techniques.

---

## 🔮 Future Enhancements

* Spam probability score (confidence %)
* Phishing link detection
* Fake bank message detection
* Deployment using cloud platforms

---

## 👩‍💻 Author

**Kavi Nilavu**

---

⭐ If you like this project, give it a star!
