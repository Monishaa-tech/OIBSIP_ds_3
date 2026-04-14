from flask import Flask, render_template, request, session
import pickle

app = Flask(__name__)
app.secret_key = "secret123"   # REQUIRED for session

model = pickle.load(open("model/spam_model.pkl", "rb"))
vectorizer = pickle.load(open("model/vectorizer.pkl", "rb"))

# 🔥 KEYWORDS
spam_keywords = ["win", "won", "lottery", "prize", "free", "cash", "offer", "reward"]

def is_spam_keyword(text):
    text = text.lower()
    return any(word in text for word in spam_keywords)


@app.route("/")
def home():
    # ✅ Initialize fresh session lists
    if "spam_list" not in session:
        session["spam_list"] = []

    if "ham_list" not in session:
        session["ham_list"] = []

    return render_template("index.html",
                           spam_list=session["spam_list"],
                           ham_list=session["ham_list"])


@app.route("/predict", methods=["POST"])
def predict():
    message = request.form["message"]

    spam_list = session.get("spam_list", [])
    ham_list = session.get("ham_list", [])

    # 🔥 RULE CHECK FIRST
    if is_spam_keyword(message):
        spam_list.append({"text": message, "category": "Spam"})
    else:
        data = vectorizer.transform([message])
        pred = model.predict(data)[0]

        if pred == 1:
            spam_list.append({"text": message, "category": "Spam"})
        else:
            ham_list.append({"text": message, "category": "Safe"})

    # 🔥 SAVE BACK TO SESSION
    session["spam_list"] = spam_list
    session["ham_list"] = ham_list

    return render_template("index.html",
                           spam_list=spam_list,
                           ham_list=ham_list)


# 🔥 CLEAR BUTTON ROUTE
@app.route("/clear")
def clear():
    session.clear()
    return render_template("index.html", spam_list=[], ham_list=[])


if __name__ == "__main__":
    app.run(debug=True)