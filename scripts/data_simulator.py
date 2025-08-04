from faker import Faker
import random
import time
import json

fake = Faker()

def generate_transaction():
    return {
        "amount": round(random.uniform(1, 1000), 2),
        "transaction_type": random.choice(["POS", "Online", "ATM"]),
        "timestamp": fake.date_time_this_year().isoformat(),
        "location": fake.city(),
        "device_type": random.choice(["Mobile", "Desktop", "Tablet"])
    }

if __name__ == "__main__":
    print("Simulating live transaction stream... Press Ctrl+C to stop.\n")
    try:
        while True:
            transaction = generate_transaction()
            print(json.dumps(transaction, indent=2))
            time.sleep(2)
    except KeyboardInterrupt:
        print("\nStreaming stopped.")