# ---------------- COMPANY LOGIN SYSTEM ----------------

# Company Database (Email : Password)
company_users = {
    "rahul@gmail.com": "rahul123",
    "priya@gmail.com": "priya123",
    "amit@gmail.com": "amit123",
    "devansh@gmail.com": "python123",
    "john@gmail.com": "john123"
}

# Hash Set to store users who have already logged in
logged_in_users = set()

while True:

    print("\n========== COMPANY LOGIN ==========")

    email = input("Enter Email (or type exit): ")

    if email.lower() == "exit":
        break

    password = input("Enter Password: ")

    # Check Email
    if email not in company_users:
        print("❌ Email does not exist.")
        continue

    # Check Password
    if company_users[email] != password:
        print("❌ Incorrect Password.")
        continue

    # First Login
    if email not in logged_in_users:
        logged_in_users.add(email)

        print("\n✅ Login Successful")
        print("🎉 Welcome to ABC Company")
        print("📧 Welcome Email Sent")

    # Already Logged In
    else:
        print("\n✅ Login Successful")
        print("👋 Welcome Back")
        print("📧 Welcome Email Already Sent")

print("\nUsers Logged In Today:")
for email in logged_in_users:
    print(email)