# 📧 Email Spam Detection System

## 📌 Overview

This project detects whether an email is:

* Spam ❌
* Safe (Inbox) ✅

It uses a combination of:

* Machine Learning
* Rule-based keyword filtering

---

## 🚀 Features

* Detect spam emails instantly
* Separate Inbox and Spam
* Count-based display
* Expand to view messages
* Clean UI with animation

---

## 🧠 Tech Stack

* Python
* Flask
* Scikit-learn
* HTML, CSS

---

## 📂 Project Structure

```
OIBSIP_ds_3/
│── model/
│── static/
│── templates/
│── app.py
│── train_model.py
│── requirements.txt
│── README.md
```

---

## ▶️ How to Run

1. Navigate:

```
cd OIBSIP_ds_3
```

2. Install dependencies:

```
pip install -r requirements.txt
```

3. Train model:

```
python train_model.py
```

4. Run app:

```
python app.py
```

5. Open:

```
http://127.0.0.1:5000
```

---

## 📊 How It Works

1. User enters email text
2. System checks keywords (win, lottery, free, etc.)
3. Then ML model validates
4. Email is classified as:

   * Spam
   * Inbox

---

## 🎯 Output

* Inbox count
* Spam count
* Expand to view messages

---

## 💡 Future Improvements

* Use real email dataset (SMS Spam Dataset)
* Add accuracy metrics
* Deploy as web app

---

## 👨‍💻 Author

Monishaa V
