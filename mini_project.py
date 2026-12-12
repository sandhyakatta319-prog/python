                  # dictionary of word
# Create a program that manages a dictionary of word meanings. The program should allow users to perform the following actions:
dictionary = {}
while True:
    print()
    print("Dictionary Management System")
    print("1.Add a Word")
    print("2.Search for Meaning")
    print("3.Display All Words")
    print("4.Update Meaning")
    print("5.Delete Word")
    print("6.Exist")
    print()
    choice = input("Enter your choice(1-6): ")
    if choice == "1":
        word = input("Enter the Word: ")
        if word in dictionary:
            print("Word already exists")
        else:
            meaning = input("Enter the Meaning: ")
            dictionary[word] = meaning
            print("Word added Successfully!")
    elif choice == "2":
        word = input("Enter the word to search: ")
        if word in dictionary:
            print(f"Meaning : {dictionary[word]}")
        else:
            print("word is not found in dictionary")
    elif choice == "3":
        if dictionary:
            print("Words and their Meaning:")
            for word, meaning in dictionary.items():
                print(f"{word} : {meaning}")
        else:
            print("dictionary is empty")
    elif choice == "4":
        word = input("Enter the word to update meaning: ")
        new_meaning = input("Enter the new meaning: ")
        if word in dictionary:
            dictionary[word] = new_meaning
            print("Meaning updates Successfuly")
            print(f"updated meaning: {new_meaning}")
        else:
            print("word not updated in dictionary")
    elif choice == "5":
        word = input("enter a word to delete: ")
        if word in dictionary:
            dictionary.pop(word)
            print("Word deleted successfully")
        else:
            print("Word not found in dictionary")
    elif choice == "6":
        print("exist....")
        break
    else:
        print("Invaild choice! please check your choice(1-6)")