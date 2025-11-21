real_id = "10242008"
real_pass = "ILoveBanking#"

print("Welcome to the Python Banking ATM. Log in below.")

logged_in = " "
tries = 0
transactions = []

#RUNS AFTER USER LOGS IN
def after_log():
        default_balance = 12839
        print("Below, you may view your current bank balance.")
        print("Your current bank balance is:  $", default_balance)
        bank_choice = input("Do you wish to Deposit or Withdraw? (d/w) ")
        if bank_choice == "d":
            amt_to_depo = int(input("How much do you want to deposit? "))
            default_balance = default_balance + amt_to_depo
            transa_depo = "You have deposited $", amt_to_depo, "into your account."
            transactions.append(transa_depo)
            print("\nYou have deposited $", amt_to_depo, "into your account.")
            print("Your new bank balance is:  $", default_balance)
        if bank_choice == "w":
            amt_to_withdraw = int(input("How much do you want to withdraw? "))
            default_balance = default_balance - amt_to_withdraw
            transa_with = "You have withdrawn $", amt_to_withdraw, "into your account."
            transactions.append(transa_with)
            print("\nYou have withdrawn $", amt_to_withdraw, "into your account.")
            print("Your new bank balance is:  $", default_balance)

        trans = input("Do you wish to see your transactions? (y/n): ")
        if trans == "y":
            print("\n")
            print(*transactions, sep='\n')

        log_out = input("\nDo you wish to log out? (y/n) ")
        if log_out == "y":
            print("Goodbye!")
        elif log_out == "n":
                after_log()
        else:
            print("Third party software detected. You have been automatically logged out.")

#RUNS LOGGING IN PROCESS
def logging_process():
    logged_in = "no"
    tries = 5

    while logged_in == "no" and tries > 0:
        id = str(input("What is your PBA ATM ID? "))
        password = str(input("What is your password? "))
        if id == real_id and password == real_pass:
            logged_in = "yes"
            print("You have successfully logged in.\n")
            after_log()
        else:
            print("Username or password incorrect. Try again.")
            logged_in = "no"
            tries -= 1

#SKIP LOGIN FOR TEST
skip = input("Test? (y/n): ")
if skip == "y":
    logged_in = "yes"
    tries = 0
    after_log()
elif skip == "n":
    logging_process()

