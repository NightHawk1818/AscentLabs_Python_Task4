
slang_dictionary = {
    "Lit": "Something exciting or amazing",
    "Ghosting": "Suddenly stopping communication with someone",
    "GOAT": "Greatest Of All Time",
    "Noob": "A beginner or inexperienced person",
    "Sus": "Something suspicious or doubtful"
}

while True:
    print("\n===== CAMPUS SLANG DICTIONARY =====")
    print("1. Search for a slang term")
    print("2. Add a new slang term")
    print("3. Display all slang terms")
    print("4. Exit")

    choice = input("\nEnter your choice: ")

    if choice == "1":
        term = input("Enter the slang term to search: ")

        if term.lower() in [key.lower() for key in slang_dictionary]:
            for key, meaning in slang_dictionary.items():
                if key.lower() == term.lower():
                    print(f"\n{key}: {meaning}")
                    break
        else:
            print("Term not found in the dictionary!")

    elif choice == "2":
        term = input("Enter the new slang term: ").strip()

        if not term:
            print("Slang term cannot be empty!")
            continue

        if term.lower() in [key.lower() for key in slang_dictionary]:
            print("This term already exists!")
        else:
            meaning = input("Enter its meaning: ").strip()

            if meaning:
                slang_dictionary[term] = meaning
                print(f"'{term}' added successfully!")
            else:
                print("Meaning cannot be empty!")

    elif choice == "3":
        if slang_dictionary:
            print("\n===== ALL SLANG TERMS =====")
            for term, meaning in slang_dictionary.items():
                print(f"{term}: {meaning}")
        else:
            print("The dictionary is empty!")

    elif choice == "4":
        print("Exiting Campus Slang Dictionary. Goodbye!")
        break

    else:
        print("Invalid choice! Please enter a number between 1 and 4.")
