class Contact:
    def __init__(self):
        self.mydict={}
    def add_contact(self,name):
        enter1=int(input("Enter number: "))
        self.mydict[name]=enter1
    def remove_contact(self,name):
        if name in self.mydict:
            del self.mydict[name]
        else:
            print("Opps!There is no such contact")
    def show(self):
        if not self.mydict:
            print("Empty!")
        else:
            for x,y in self.mydict.items():
                print(f"{x}-{y}")
app=Contact()
while True:
    print("                                Press 1 to add ")
    print("                                Press 2 to remove")
    print("                                Press 3 to show")
    try:
        enter2=int(input("Enter: "))
        if enter2==1:
            add=input("Add: ")
            app.add_contact(add)
        elif enter2==2:
            remove=input("Remove: ")
            app.remove_contact(remove)
        elif enter2==3:
            app.show()
        else:
            print("Opps!invalid input")
    except ValueError:
        print("Invalid input!Please enter numbers only")