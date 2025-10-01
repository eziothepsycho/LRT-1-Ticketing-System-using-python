# LRT-1 Station List
stations_lrt1 = [
    "Fernando Poe Jr.", "Balintawak", "Monumento", "5th Avenue", "R. Papa",
    "Abad Santos", "Blumentritt", "Tayuman", "Bambang", "Doroteo Jose",
    "Carriedo", "Central Terminal", "United Nations", "Pedro Gil", "Quirino",
    "Vito Cruz", "Gil Puyat", "Libertad", "EDSA", "Baclaran",
    "Redemptorist–Aseana", "MIA Road", "PITX", "Ninoy Aquino Avenue", "Dr. Santos"
]

# Fare calculation based on distance
def calculate_fare(start, end):
    distance = abs(end - start)
    base_fare = 15
    fare = base_fare + (distance // 2) * 5
    return fare

# Coin payment loop
def collect_payment(total_price):
    total = 0
    print("\nPlease insert coins (1, 5, 10, 20).")
    while total < total_price:
        try:
            coin = int(input("Insert a coin: "))
            if coin in [1, 5, 10, 20]:
                total += coin
                print(f"You inserted ₱{coin}. Total now: ₱{total}")
            else:
                print("Invalid coin. Please insert 1, 5, 10, or 20 pesos only.")
        except ValueError:
            print("Invalid input. Please enter a number.")
    return total

# Main ticketing loop
while True:
    print("\n--- LRT-1 Stations ---")
    for i, station in enumerate(stations_lrt1, start=1):
        print(f"{i}. {station}")

    try:
        start = int(input("\nEnter your starting station [1-25]: ")) - 1
        end = int(input("Enter your destination station [1-25]: ")) - 1

        if not (0 <= start < 25 and 0 <= end < 25):
            print("Invalid station number. Please enter a number between 1 and 25.")
            continue
        if start == end:
            print("Starting and destination stations cannot be the same.")
            continue

        print(f"You chose: {stations_lrt1[start]} ➡ {stations_lrt1[end]}")
        quantity = int(input("Enter ticket quantity: "))
        fare = calculate_fare(start, end)
        total_price = fare * quantity
        print(f"Total fare: ₱{total_price}")

        total_paid = collect_payment(total_price)
        if total_paid > total_price:
            print(f"Payment complete! Change: ₱{total_paid - total_price}")
        else:
            print("Payment complete! Thank you.")

        print("\n---- LRT-1 TICKET ----")
        print(f"From: {stations_lrt1[start]}")
        print(f"To: {stations_lrt1[end]}")
        print(f"Quantity: {quantity}")
        print(f"Fare per ticket: ₱{fare}")
        print(f"Total: ₱{total_price}")
        print("Have a safe trip!")
        print("----------------------")

        again = input("\nDo you want to buy another ticket? (Yes/No): ").lower()
        if again != "yes":
            print("Thank you for using the LRT-1 ticketing system by Ezio.")
            break

    except ValueError:
        print("Invalid input. Please enter numbers only.")