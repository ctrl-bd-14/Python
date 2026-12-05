passengerName = input("Enter passenger name: ")
destination = input("Enter destination: ")
ticketPrice = 150.00  
studentDiscount = input("Is the passenger a student? (yes/no): ")

print("\n--- Ticket Details ---")
print("Passenger Name:", passengerName)
print("Destination:", destination)
if studentDiscount.lower() == "yes":
    discountedPrice = ticketPrice * 0.8 
    print("Ticket Price (after student discount): $", discountedPrice)
else:
    print("Ticket Price: $", ticketPrice)


budget = float(input("\nEnter your budget: "))

print("\n--- Budget Check ---")

if studentDiscount.lower() == "yes":
    if discountedPrice <= budget:
        print("You can afford the ticket with the student discount.")
    else:
        print("You cannot afford the ticket even with the student discount.")
else:
    if ticketPrice <= budget:
        print("You can afford the ticket.")
    else:
        print("You cannot afford the ticket.")


print("\n--- Swap ---")

ticketPriceA = 150.00
ticketPriceB = 200.00
temp = ticketPriceA
ticketPriceA = ticketPriceB
ticketPriceB = temp

print("Ticket Price A after swap: $", ticketPriceA)
print("Ticket Price B after swap: $", ticketPriceB)