travel_destinations = ["Cebu", "Manila", "Davao", "Baguio", "Palawan"]

print("=== ALL TRAVEL DESTINATIONS ===")
for all in travel_destinations:
  print(all)

print("\nDestinations from index 1 to 3: ")
print(travel_destinations[1:4])


search = input("\nEnter a destination to search for: ")

if any(all == search for all in travel_destinations):
    print(f"{search} exists in the list.")
else:
    print(f"{search} does NOT exist in the list.")

travel_destinations[2] = "Iloilo"

print("\n === Updated Travel Destinations ===")
for all in travel_destinations:
    print(all)

# The code travel_destinations = ["Cebu", "Manila", "Davao"] creates a list, which is a Python data structure used to store multiple values. 
# Here, the list contains three strings, each representing a travel destination. 
# The variable travel_destinations simply holds this list so you can use or modify the destinations later in your program.
