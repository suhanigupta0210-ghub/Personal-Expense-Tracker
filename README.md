# 💰 Personal Expense Tracker

A Python-based Personal Expense Tracker that helps users record, manage, analyse and monitor their daily expenses through a command-line application and an interactive Streamlit dashboard.

## 🚀 Features

### 1. Expense Management
- Add new expenses.
- View all recorded expenses.
- Edit existing expenses.
- Delete expenses.
- Search expenses by category.
- Sort expenses by amount and date.

### 2. Expense Analysis
- Calculate total spending.
- Count total transactions.
- Generate category-wise expense summaries.
- Generate monthly expense summaries.
- Visualise spending through interactive charts.

### 3. Budget Management
- Set monthly budgets.
- View monthly budget summaries.
- Track total spending against the budget.
- Monitor remaining budget.
- Get notifications when the budget is exceeded.

### 4. Additional Features
- Export expense records to CSV.
- Download expense reports.
- Automatically save expense and budget records.
- Validate user inputs.

## Dashboard Preview

Here is a preview of the Streamlit dashboard:

![Expense Tracker Dashboard](./dashboard.png.png)

## 🛠️ Technologies Used

- Python
- Streamlit
- Pandas
- JSON
- CSV
- Datetime Module

## 📁 Project Structure

```text
Personal_Expense_Tracker/
│
├── main.py
├── dashboard.py
├── expenses.json
├── budgets.json
├── expenses.csv
├── requirements.txt
├── README.md
└── .gitignore
```

**Note:** The JSON and CSV files are generated locally to store expense and budget information. They are excluded from GitHub using `.gitignore`.

## ⚙️ Installation and Setup

### Step 1: Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### Step 2: Open the Project Folder

```bash
cd Personal_Expense_Tracker
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Run the CLI Application

```bash
python main.py
```

### Step 5: Run the Streamlit Dashboard

```bash
python -m streamlit run dashboard.py
```

## 💾 Data Storage

The project uses JSON files for persistent data storage:

- `expenses.json` – Stores expense records.
- `budgets.json` – Stores monthly budget information.
- `expenses.csv` – Stores exported expense records.

Both the CLI application and Streamlit dashboard use the same JSON files, ensuring data consistency.

## 🔮 Future Improvements

- Add user authentication.
- Introduce advanced spending analytics.
- Improve dashboard customisation.
- Add expense visualisation with more chart types.
- Explore database integration.

## 👩‍💻 Author

Developed as a Python learning project to practise programming concepts, file handling, data management and web application development.