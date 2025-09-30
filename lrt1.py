stations_lrt1 = ["1. Fernando Poe Jr. - P15", "2. Balintawak - P15", "3. Monumento - P20", "4. 5th Avenue - P20",
                 "5. R. Papa - P20", "6. Abad Santos - P25", "7. Blumentritt - P25", "8. Tayuman - P25",
                 "9. Bambang - P30", "10. Doroteo Jose - P30", "11. Carriedo - P30", "12. Central Terminal - P35",
                 "13. United Nations - P35", "14. Pedro Gil - P35", "15. Quirino - P40", "16. Vito Cruiz - P40",
                 "17. Gil Puyat - P40", "18. Libertad - P45", "19. EDSA - P45", "20. Baclaran - P45",
                 "21. Redemptorist–Aseana - P50", "22. MIA Road - P50",
                 "23. PITX - P50", "24. Ninoy Aquino Avenue - P50", "25. Dr. Santos - P50"]
fare = [15, 15, 20, 20, 20, 25, 25, 25, 30, 30, 30, 35, 35, 35, 40, 40, 40, 45, 45, 45, 50, 50, 50, 50, 50]
for i in stations_lrt1:
    print(i)

while True:
    starting_stations = int(input("\nEnter your starting station [1-25]: "))
    destination_stations = int(input("Enter your destination station [1-25]: "))

    if (starting_stations < 1 or starting_stations > 25) or (destination_stations < 1 or destination_stations > 25):
        print("Invalid number. Enter only [1-25]")
        continue

    if starting_stations == destination_stations:
        print("Invalid choices, please try again")
        continue
    else:
        print(f"You chose: {stations_lrt1[starting_stations - 1]} and {stations_lrt1[destination_stations - 1]}")

    quantity = int(input("\nEnter the quantity of the ticket: "))
    total_price = fare[destination_stations - 1] * quantity
    print(f"The total price is: {total_price}")

    print("\nPlease insert a coins like (1, 5, 10, 20).")
    total = 0
    while total < total_price:
            coin = int(input("Insert a coin now: "))
            if coin in [1, 5, 10 ,20]:
                total += coin
                print(f"You inserted {coin}! The total now is: {total}")
            else:
                print("Please insert a coin with the exact value of [1, 5, 10 ,20].")
    if total == total_price:
        print("Payment complete! Thank you for buying a ticket.")
    elif total > total_price:
        change = total - total_price
        print(f"Payment complete! You have a change of {change}. Thank you for buying a ticket.")

    print("\n---- LRT-1 TICKET ----")
    print(f"From: {stations_lrt1[starting_stations - 1]}")
    print(f"To: {stations_lrt1[destination_stations - 1]}")
    print(f"Quantity: {quantity}")
    print(f"Fare: {total_price} pesos")
    print("Have a safe trip!")
    print("----------------------")

    print("\nDo you want to buy another ticket?")
    print("Yes/No")
    again = input("Enter your choice: ")
    if again.lower() != "yes":
        print("Thank you for using the LRT-1 ticketing system by ezio")
        break




