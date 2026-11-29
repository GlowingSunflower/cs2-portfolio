print("=== Science Club Supply Organizer ===")
supplies = ["Glue", "Scissors", "Paper"]

print("Original Supplies: ")
print(supplies)

supplies.append("Tape")
print("\nAfter Adding Tape: ")
print(supplies)

supplies.insert(1, "Markers")
print("\nAfter Inserting Markers: ")
print(supplies)

supplies.remove("Glue")
print("\nAfter Removing Glue: ")
print(supplies)

print("Total Supplies: ", len(supplies))

# Using pieces of the code, append("Tape") adds an item to the end, insert(1, "Markers") places an item in a specific position, and remove("Glue") deletes an item from the list.
# Finally, len(supplies) counts how many items remain after all the changes.
