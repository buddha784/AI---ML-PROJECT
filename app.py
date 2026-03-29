import streamlit as st

st.set_page_config(page_title="Finance Advisor", page_icon="💰")

st.title("💰 Personal Finance Advisor")

# ---------------- SESSION ----------------
if "transactions" not in st.session_state:
    st.session_state.transactions = []

# ---------------- USER INPUT ----------------
st.sidebar.header("👤 Your Info")

income = st.sidebar.number_input("Monthly Income", 0, 1000000)
budget = st.sidebar.number_input("Monthly Budget", 0, 1000000)

st.sidebar.markdown("---")

# ---------------- ADD EXPENSE ----------------
st.subheader("➕ Add Expense")

amount = st.number_input("Amount", 0)
category = st.selectbox(
    "Category",
    ["Food", "Transport", "Shopping", "Bills", "Other"]
)

if st.button("Add Transaction"):
    st.session_state.transactions.append({
        "amount": amount,
        "category": category
    })
    st.success("Transaction Added!")

# ---------------- SHOW DATA ----------------
st.subheader("📊 Spending Summary")

total_spent = sum(t["amount"] for t in st.session_state.transactions)
remaining = income - total_spent

st.write(f"💸 Total Spent: ₹{total_spent}")
st.write(f"💰 Remaining: ₹{remaining}")

# ---------------- CATEGORY ANALYSIS ----------------
st.subheader("📂 Category Breakdown")

category_totals = {}

for t in st.session_state.transactions:
    cat = t["category"]
    category_totals[cat] = category_totals.get(cat, 0) + t["amount"]

st.write(category_totals)

# ---------------- SMART ADVICE ----------------
st.subheader("🤖 Smart Advice")

if total_spent > budget:
    st.error("⚠️ You have exceeded your budget!")

if total_spent > income * 0.8:
    st.warning("⚠️ You are spending more than 80% of your income!")

if "Food" in category_totals and category_totals["Food"] > income * 0.3:
    st.info("🍔 You are spending a lot on food. Try reducing eating out.")

if remaining > income * 0.2:
    st.success("💰 Great! You are saving well!")

# ---------------- INVESTMENT TIP ----------------
st.subheader("📈 Investment Suggestion")

if remaining > 0:
    st.write("👉 Consider investing in SIP, mutual funds, or savings accounts.")
else:
    st.write("👉 Focus on reducing expenses before investing.")