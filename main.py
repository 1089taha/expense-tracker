import streamlit as st

st.title("Smart Personal Expense Tracker")

# -------------------------------
# Global Data Structure
# -------------------------------
if "expenses" not in st.session_state:
    st.session_state.expenses = []


# -------------------------------
# Helper Function
# -------------------------------
def generate_id():
    return len(st.session_state.expenses) + 1


# -------------------------------
# Add Expense
# -------------------------------
st.header("Add Expense")

date = st.text_input("Enter date (YYYY-MM-DD)")
category = st.selectbox("Select category", ["Food", "Travel", "Bills", "Other"])
amount_input = st.text_input("Enter amount")
note = st.text_input("Enter note (optional)")

if st.button("Add Expense"):
    if date != "" and amount_input != "":
        amount = float(amount_input)

        expense = {
            "id": generate_id(),
            "date": date,
            "category": category,
            "amount": amount,
            "note": note
        }

        st.session_state.expenses.append(expense)
        st.success("Expense added successfully!")
    else:
        st.warning("Please fill all required fields.")


# -------------------------------
# View Expenses
# -------------------------------
st.header("View All Expenses")

if len(st.session_state.expenses) == 0:
    st.info("No expenses recorded yet.")
else:
    for e in st.session_state.expenses:
        st.write(
            f"ID: {e['id']} | Date: {e['date']} | "
            f"Category: {e['category']} | Amount: {e['amount']} | Note: {e['note']}"
        )


# -------------------------------
# Total & Average Expense
# -------------------------------
st.header("Total & Average Expense")

if len(st.session_state.expenses) > 0:
    total = 0
    for e in st.session_state.expenses:
        total += e["amount"]

    average = total / len(st.session_state.expenses)

    st.success(f"Total Expense: {total}")
    st.success(f"Average Expense: {average}")
else:
    st.warning("No expenses available.")


# -------------------------------
# Filter by Month
# -------------------------------
st.header("Filter Expenses by Month")

month = st.text_input("Enter month (MM)")

if st.button("Filter"):
    found = False
    for e in st.session_state.expenses:
        if e["date"][5:7] == month:
            st.write(e)
            found = True

    if not found:
        st.info("No expenses found for this month.")


# -------------------------------
# Delete Expense
# -------------------------------
st.header("Delete Expense")

delete_id_input = st.text_input("Enter Expense ID to delete")

if st.button("Delete Expense"):
    delete_id = int(delete_id_input)

    for i in range(len(st.session_state.expenses)):
        if st.session_state.expenses[i]["id"] == delete_id:
            st.session_state.expenses.pop(i)
            st.success("Expense deleted successfully!")
            break


# -------------------------------
# Budget Check
# -------------------------------
st.header("Budget Check")

budget_input = st.text_input("Enter your budget")

if st.button("Check Budget"):
    budget = float(budget_input)

    total = 0
    for e in st.session_state.expenses:
        total += e["amount"]

    if total > budget:
        st.error("You are over budget!")
    elif total >= 0.8 * budget:
        st.warning("You are close to your budget limit.")
    else:
        st.success("Good job! Your spending is under control.")
