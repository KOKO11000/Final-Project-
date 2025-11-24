from sqlmodel import SQLModel, create_engine,Session,text


engine = create_engine("mysql+mysqlconnector://root:@localhost/project", echo=True)



class ClientQuary:
    def show_menu():
        print(f"Wellcom agent ☺!" )
        print("What do you want to do today?")
        print("1. report. \n2. add Terrorist. \n3. Exit.")

    def quary_from_client():
        try:
            the_quary = input("Enter your quary here: ")        
            with Session(engine) as session:
                session.exec(text(the_quary))       
        except Exception as a:
            print(a)

b = ClientQuary.show_menu()
a =ClientQuary.quary_from_client()