class BankAccount:
    __accountNumber = None
    __accountHolder = None
    __balance = None

    def __init__(self, accountNumber, accountHolder):
        BankAccount.__accountNumber = accountNumber
        BankAccount.__accountHolder = accountHolder
        BankAccount.__balance = 0

    def deposit(self, value):
        BankAccount.__balance += value
        print(f"Deposited: {value}rs")

    def withdraw(self, value):
        BankAccount.__balance -= value
        print(f"Withdrawn: {value}rs")

    def getAccountInfo(self):
        print(f"Account Number: {BankAccount.__accountNumber}");
        print(f"Account Holder: {BankAccount.__accountHolder}");
        print(f"Balance: {BankAccount.__balance}rs");

      # I have Created a BankAccount object


account = BankAccount(12345, "John Doe");

# and performed deposits and withdrawals
account.deposit(1000);
account.withdraw(500);
account.deposit(200);

# Displayed Final Account Infp
account.getAccountInfo();