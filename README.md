# 📊 Django Data Science Regression App

A user-friendly web application built using **Django** that performs:

* 📈 Simple Linear Regression
* 📊 Multiple Linear Regression
* 🔍 Logistic Regression

This project allows users to upload data, input values, and get predictions directly from a web interface.

---

## 🚀 Features

* Upload dataset (`.csv`)
* Perform regression analysis
* Predict outputs based on user input
* Clean and simple UI
* Integrated with Python ML libraries

---
### Input->>
![Alt_Input](screenshort/input.png)

### Output->>
![Alt_Output](screenshort/Output.png)

---
## 🛠️ Tech Stack

* **Backend:** Python, Django
* **Frontend:** HTML, CSS
* **Libraries:** Pandas, NumPy, Scikit-learn

---

## 📂 Project Structure

```
DS_DJANGO_PROJECT/
│── manage.py
│── data.csv
│── requirements.txt
│── app/
│   ├── views.py
│   ├── models.py
│   ├── templates/
│   └── forms.py
```

---

## ⚙️ Installation & Setup

### 1️⃣ Clone the repository

```
git clone https://github.com/your-username/your-repo-name.git
cd your-repo-name
```

### 2️⃣ Create virtual environment

```
python -m venv venv
venv\Scripts\activate   # Windows
```

### 3️⃣ Install dependencies

```
pip install -r requirements.txt
```

### 4️⃣ Run migrations

```
python manage.py migrate
```

### 5️⃣ Start server

```
python manage.py runserver
```

👉 Open in browser:
http://127.0.0.1:8000/

---

## 📥 Input

The application accepts:

* CSV dataset (`data.csv`)
* User input values through form fields

### Example Input:

```
Feature1 = 1200
Feature2 = 3
Feature3 = 5
```

---

## 📤 Output

The application returns:

* Predicted value (for regression)
* Classification result (for logistic regression)

### Example Output:

```
Predicted Price: ₹ 5,45,000
```

---

## 📊 Dataset

* The dataset used is stored as `data.csv`
* It contains features required for regression and classification

---

## 📌 Future Improvements

* Add data visualization (graphs)
* Deploy on cloud (Heroku / AWS)
* Improve UI with Bootstrap
* Add model accuracy metrics

---

## 🤝 Contributing

Feel free to fork this repository and contribute!

---

## 📜 License

This project is open-source and free to use.

---

## 👩‍💻 Author

**Ayushi Rathore**

---
