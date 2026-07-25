import time

# Correct credentials
USERNAME = "admin"
PASSWORD = "12345"

failed_attempts = 0
MAX_ATTEMPTS = 5
LOCK_TIME = 30  # seconds (Use 900 for 15 minutes)

print("===== Login Attempt Control System =====")

while True:
    username = input("Enter Username: ")
    password = input("Enter Password: ")

    if username == USERNAME and password == PASSWORD:
        print("\nLogin Successful!")
        failed_attempts = 0

        with open("login_logs.txt", "a") as file:
            file.write(f"SUCCESS: User '{username}' logged in at {time.ctime()}\n")

        break

    else:
        failed_attempts += 1

        print("\nInvalid Username or Password.")
        print(f"Failed Attempts: {failed_attempts}/{MAX_ATTEMPTS}")

        with open("login_logs.txt", "a") as file:
            file.write(f"FAILED: User '{username}' at {time.ctime()}\n")

        if failed_attempts >= MAX_ATTEMPTS:
            print("\nAccount Locked!")
            print(f"Please wait {LOCK_TIME} seconds...")

            with open("login_logs.txt", "a") as file:
                file.write(f"LOCKED: Account locked at {time.ctime()}\n")

            time.sleep(LOCK_TIME)

            print("\nLock period ended. You may try again.")
            failed_attempts = 0