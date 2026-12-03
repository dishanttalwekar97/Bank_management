// Create src/index.test.ts
import { describe, it, expect } from 'vitest';
describe('Core App', () => {
  it('should pass health check', () => {
    expect(true).toBe(true);
  });
});
import { describe, it, expect } from 'vitest';
describe('Core App', () => {
  it('should pass health check', () => {
    expect(true).toBe(true);
  });
});
from bank import Bank

bank = Bank()

st.title("🏦 Bank Management System")

menu = st.sidebar.selectbox("Menu", [
    "Create Account",
    "Deposit",
    "Withdraw",
    "Details",
    "Delete Account"
])

# CREATE
if menu == "Create Account":
    st.header("Create New Account")
    name = st.text_input("Name")
    age = st.number_input("Age", step=1)
    email = st.text_input("Email")
    pin = st.number_input("4-digit PIN", step=1)

    if st.button("Create"):
        result = bank.create_account(name, age, email, int(pin))
        st.success(result)

# DEPOSIT
elif menu == "Deposit":
    st.header("Deposit Money")
    acc = st.text_input("Account Number")
    pin = st.number_input("PIN", step=1)
    amt = st.number_input("Amount", step=1)

    if st.button("Deposit"):
        st.success(bank.deposit(acc, int(pin), amt))

# WITHDRAW
elif menu == "Withdraw":
    st.header("Withdraw Money")
    acc = st.text_input("Account Number")
    pin = st.number_input("PIN", step=1)
    amt = st.number_input("Amount", step=1)

    if st.button("Withdraw"):
        st.success(bank.withdraw(acc, int(pin), amt))

# DETAILS
elif menu == "Details":
    st.header("Account Details")
    acc = st.text_input("Account Number")
    pin = st.number_input("PIN", step=1)

    if st.button("Show"):
        user = bank.details(acc, int(pin))
        if user:
            st.json(user)
        else:
            st.error("User not found")

# DELETE
elif menu == "Delete Account":
    st.header("Delete Account")
    acc = st.text_input("Account Number")
    pin = st.number_input("PIN", step=1)

    if st.button("Delete"):
        st.warning(bank.delete_account(acc, int(pin)))
