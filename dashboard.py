import streamlit as st
import json
from datetime import datetime
import pandas as pd

# Page configuration
st.set_page_config(
    page_title="Expense Tracker",
    page_icon="💰",
    layout="wide",
    initial_sidebar_state="expanded"
)
st.markdown("""
<style>

.main {
    background-color: #f8f9fc;
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 2rem;
}

[data-testid="stMetric"] {
    background-color: white;
    padding: 20px;
    border-radius: 12px;
    border: 1px solid #e5e7eb;
    box-shadow: 0 2px 5px rgba(0,0,0,0.05);
}

[data-testid="stSidebar"] {
    background-color: #f0f2f6;
}

</style>
""", unsafe_allow_html=True)

# Sidebar
st.sidebar.title("💰 Expense Tracker")

menu = st.sidebar.radio(
    "Navigation",
    [
        "Dashboard",
        "Add Expense",
        "View Expenses",
        "Edit Expense",
        "Delete Expense",
        "Search & Filter",
        "Analytics",
        "Budget Tracker",
        "Download Reports"
    ]
)

# Main heading
st.title("💰 Personal Expense Tracker")

st.write(f"Welcome! You are currently viewing: {menu}")

# Load expenses from JSON file
try:
    with open("expenses.json", "r") as file:
        expenses = json.load(file)

except (FileNotFoundError, json.JSONDecodeError):
    expenses = []

# Load budgets from JSON file
try:
    with open("budgets.json", "r") as file:
        budgets = json.load(file)

except (FileNotFoundError, json.JSONDecodeError):
    budgets = {}

# Calculate total expenses
total_amount = sum(expense["amount"] for expense in expenses)

# Calculate number of transactions
total_transactions = len(expenses)

# Calculate current month's spending
current_month = datetime.today().strftime("%Y-%m")

monthly_amount = sum(
    expense["amount"]
    for expense in expenses
    if expense.get("date", "").startswith(current_month)
)

# Display metrics only on Dashboard page
if menu == "Dashboard":

    st.subheader("Your Expense Summary")

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Total Expenses",
        f"₹{total_amount:,.2f}"
    )

    col2.metric(
        "Total Transactions",
        total_transactions
    )

    col3.metric(
        "This Month's Spending",
        f"₹{monthly_amount:,.2f}"
    )
    st.divider()

    st.subheader("🕒 Recent Transactions")

    if expenses:

        recent_expenses = sorted(
            expenses,
            key=lambda x: x.get("date", ""),
            reverse=True
        )[:5]

        st.dataframe(
            recent_expenses,
            use_container_width=True,
            hide_index=True
        )

    else:
        st.info("No recent transactions available.")
        
    st.divider()

    st.subheader("📊 Spending by Category")

    if expenses:

        category_totals = {}

        for expense in expenses:

            category = expense.get("category", "Other")
            amount = expense.get("amount", 0)

            category_totals[category] = (
                category_totals.get(category, 0) + amount
            )

        category_df = pd.DataFrame(
            list(category_totals.items()),
            columns=["Category", "Amount"]
        )

        category_df = category_df.set_index("Category")

        st.bar_chart(category_df)

    else:
        st.info("No expense data available for analysis.")

elif menu == "Add Expense":

    st.subheader("➕ Add a New Expense")

    st.write("Enter your expense details below.")
    
    with st.form("expense_form"):

        amount = st.number_input(
            "Enter Amount (₹)",
            min_value=0.01,
            step=1.0
        )

        category = st.text_input("Category")

        description = st.text_input("Description")

        expense_date = st.date_input("Expense Date")

        submit = st.form_submit_button("Save Expense")

    if submit:

        if category.strip() and description.strip():

            new_expense = {
                "amount": amount,
                "category": category.strip(),
                "description": description.strip(),
                "date": expense_date.strftime("%Y-%m-%d")
            }

            expenses.append(new_expense)

            with open("expenses.json", "w") as file:
                json.dump(expenses, file, indent=4)

            st.toast("Expense added successfully!", icon="✅")

        else:
            st.error("Please fill in all the fields.")
            
elif menu == "View Expenses":

    st.subheader("📋 All Your Expenses")

    if expenses:
        # Display expenses
        st.dataframe(expenses, use_container_width=True)

        # Display total
        total = sum(expense["amount"] for expense in expenses)

        st.metric("Total Spending", f"₹{total:,.2f}")

    else:
        st.info("No expenses recorded yet.")
        
elif menu == "Delete Expense":

    st.subheader("🗑️ Delete an Expense")

    if expenses:

        expense_options = [
            f"{i + 1}. {expense['category']} - ₹{expense['amount']}"
            for i, expense in enumerate(expenses)
        ]

        selected_expense = st.selectbox(
            "Select an expense to delete",
            expense_options
        )

        if st.button("Delete Selected Expense"):

            index = expense_options.index(selected_expense)

            deleted_expense = expenses.pop(index)

            with open("expenses.json", "w") as file:
                json.dump(expenses, file, indent=4)

            st.toast("Expense deleted successfully!", icon="🗑️")

    else:
        st.info("No expenses available to delete.")
        
elif menu == "Edit Expense":

    st.subheader("✏️ Edit an Expense")

    if expenses:

        expense_options = [
            f"{i + 1}. {expense['category']} - ₹{expense['amount']}"
            for i, expense in enumerate(expenses)
        ]

        selected_expense = st.selectbox(
            "Select an expense to edit",
            expense_options
        )

        index = expense_options.index(selected_expense)

        expense = expenses[index]
        
        existing_date = expense.get(
            "date",
            datetime.today().strftime("%Y-%m-%d")
        )
        with st.form("edit_expense_form"):

            amount = st.number_input(
                "Amount (₹)",
                min_value=0.01,
                value=float(expense["amount"]),
                step=1.0
            )

            category = st.text_input(
                "Category",
                value=expense["category"]
            )

            description = st.text_input(
                "Description",
                value=expense["description"]
            )

            expense_date = st.date_input(
                "Date",
                value=datetime.strptime(
                existing_date, "%Y-%m-%d"
                ).date()
            )

            update = st.form_submit_button("Update Expense")

        if update:

            if category.strip() and description.strip():

                expenses[index] = {
                    "amount": amount,
                    "category": category.strip(),
                    "description": description.strip(),
                    "date": expense_date.strftime("%Y-%m-%d")
                }

                with open("expenses.json", "w") as file:
                    json.dump(expenses, file, indent=4)

                st.toast("Expense updated successfully!", icon="✅")

                st.rerun()

            else:
                st.error("Please fill in all the fields.")

    else:
        st.info("No expenses available to edit.")

elif menu == "Search & Filter":

    st.subheader("🔍 Search and Filter Expenses")

    if expenses:

        # Search by category
        search_category = st.text_input(
            "Search by Category"
        )

        # Get available months
        months = sorted({
            expense.get("date", "")[:7]
            for expense in expenses
            if expense.get("date")
        })

        selected_month = st.selectbox(
            "Filter by Month",
            ["All Months"] + months
        )

        # Filter expenses
        filtered_expenses = []

        for expense in expenses:

            category_match = (
                search_category.strip().lower()
                in expense.get("category", "").lower()
            )

            month_match = (
                selected_month == "All Months"
                or expense.get("date", "").startswith(selected_month)
            )

            if category_match and month_match:
                filtered_expenses.append(expense)

        # Display results
        if filtered_expenses:

            st.dataframe(
                filtered_expenses,
                use_container_width=True
            )

            st.write(
                f"Total matching expenses: {len(filtered_expenses)}"
            )

        else:
            st.warning("No matching expenses found.")

    else:
        st.info("No expenses available.")
        
elif menu == "Analytics":

    st.subheader("📊 Expense Analytics")

    if expenses:

        # Category-wise spending
        category_totals = {}

        for expense in expenses:

            category = expense.get("category", "Other")
            amount = expense.get("amount", 0)

            category_totals[category] = (
                category_totals.get(category, 0) + amount
            )

        st.write("### Category-wise Spending")

        category_df = pd.DataFrame(
            list(category_totals.items()),
            columns=["Category", "Amount"]
        )

        category_df = category_df.set_index("Category")

        st.bar_chart(category_df)

        # Monthly spending
        monthly_totals = {}

        for expense in expenses:

            expense_date = expense.get("date", "")

            if expense_date:
                month = expense_date[:7]

                monthly_totals[month] = (
                    monthly_totals.get(month, 0)
                    + expense.get("amount", 0)
                )

        st.write("### Monthly Spending")

        if monthly_totals:

            monthly_df = pd.DataFrame(
                list(sorted(monthly_totals.items())),
                columns=["Month", "Amount"]
            )

            monthly_df = monthly_df.set_index("Month")

            st.line_chart(monthly_df)

        else:
            st.info("No dated expenses available for monthly analysis.")

        # Highest spending category
        highest_category = max(
            category_totals,
            key=category_totals.get
        )

        st.metric(
            "Highest Spending Category",
            highest_category,
            f"₹{category_totals[highest_category]:,.2f}"
        )

    else:
        st.info("Add some expenses to view analytics.")
        
elif menu == "Budget Tracker":

    st.subheader("💰 Monthly Budget Tracker")

    # Set monthly budget
    st.write("### Set Your Monthly Budget")

    with st.form("budget_form"):

        budget_month = st.text_input(
            "Enter Month (YYYY-MM)",
            value=datetime.today().strftime("%Y-%m")
        )

        budget_amount = st.number_input(
            "Enter Budget Amount (₹)",
            min_value=0.01,
            step=100.0
        )

        submit_budget = st.form_submit_button("Save Budget")

    if submit_budget:

        try:
            datetime.strptime(budget_month, "%Y-%m")

            budgets[budget_month] = budget_amount

            with open("budgets.json", "w") as file:
                json.dump(budgets, file, indent=4)

            st.toast("Budget saved successfully!", icon="✅")
            st.rerun()

        except ValueError:
                st.toast("Invalid month! Please use YYYY-MM format.",icon="⚠️")

    st.divider()

    # View monthly budget
    st.write("### Budget Summary")

    selected_month = st.selectbox(
        "Select Month",
        sorted(budgets.keys(), reverse=True)
    ) if budgets else None

    if selected_month:

        monthly_budget = budgets[selected_month]

        monthly_spending = sum(
            expense.get("amount", 0)
            for expense in expenses
            if expense.get("date", "").startswith(selected_month)
        )

        remaining = monthly_budget - monthly_spending

        col1, col2, col3 = st.columns(3)

        col1.metric("Monthly Budget", f"₹{monthly_budget:,.2f}")

        col2.metric("Amount Spent", f"₹{monthly_spending:,.2f}")

        col3.metric("Remaining", f"₹{remaining:,.2f}")

        progress = min(monthly_spending / monthly_budget, 1.0)

        st.progress(progress)

        if monthly_spending > monthly_budget:
            st.error("You have exceeded your monthly budget!")

        elif monthly_spending == monthly_budget:
            st.warning("You have used your entire monthly budget.")

        else:
            st.toast("Budget saved successfully!", icon="✅")
            st.rerun()
    else:
        st.info("No budgets set yet. Set your first monthly budget above.")
        
elif menu == "Download Reports":

    st.subheader("📥 Download Expense Reports")

    if expenses:

        # Convert expenses into a DataFrame
        df = pd.DataFrame(expenses)

        # Convert DataFrame into CSV
        csv_data = df.to_csv(index=False).encode("utf-8")

        st.write(
            f"You have {len(expenses)} expense records available."
        )

        st.download_button(
            label="Download CSV Report",
            data=csv_data,
            file_name="expense_report.csv",
            mime="text/csv"
        )

    else:
        st.info("No expenses available to download.")