notes = ["1.Wake up early",
         "2.Go for running",
         "3.Buy the things which are nessisary",
         "4.Buy a new phone",
         "5.Met friends",
         "6.Go for a party"
]

menu = '''
       1.Show all notes
       2.Add a note
       3.Delete a note
       4.Search for note
       5.Save notes to file
       6.Exit
       '''

def save_note():
    with open("note.txt" , "w") as f:
        for n in notes:
            f.write(f"{n} \n")

def add_note():
    new_note = input("Write a note to be added : ")
    notes.append(new_note)
    with open("note.txt" , "a") as f:
        for n in notes:
            f.write(f"{n} \n")

def delete_note():
    for n in notes:
        print(f"{n}")
    t = int(input("Enter the number of note to be deleted : ")) - 1
    del notes[t]
    for n in notes:
        print(n + "\n")

def search_note():
    keyword = input("write the keyword : ")
    found = False
    for n in notes:
        if keyword.lower() in n.lower():
            print(f"Found : {n}" )
            found = True
    if not found:
        print("No word present")
    
def exit():
    print("Thanks!! for using our app")
    print("Hope you were helped by us")

def menu_show():
    while True:
        print(menu)
        choice = int(input("Enter your choice to go with : "))
        if choice == 1:
            for n in notes:
                print(f"{n} \n")

        elif choice == 2:
            add_note()
        
        elif choice == 3:
            delete_note()

        elif choice == 4:
            search_note()
        
        elif choice == 5:
            save_note()

        elif choice == 6:
            exit()
        
        else:
            print("Invalid choice , enter the correct one")

menu_show()
