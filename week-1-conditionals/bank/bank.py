# Force the user's text to be lowercase and remove whitespace
greeting = input("Greeting: ").lower().strip()

# Determine payout based on the user's greeting
if greeting.startswith("hello"):
    print("$0")
elif greeting.startswith("h"):
    print("$20")
else:
    print("$100")
