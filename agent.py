from sqlmodel import SQLModel, create_engine,select,Field,Session, text
import time
named_tuple = time.localtime()
stri = time.strftime("%m/%d/%Y",named_tuple)
print(stri)
engine = create_engine("mysql+mysqlconnector://root:@localhost/project", echo=True)

class Agents(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    fullName: str | None =  Field(title=True)
    firstName: str | None = Field(default=True)
    age: int |None = None
    classifiction: str = Field(default=True)
    phone: str 
    joining: str = time.strftime("%m/%d/%Y",named_tuple)



    def create_db_and_tables():
        SQLModel.metadata.create_all(engine)
        print("start engine...")


    def add_to_database(agent):
        new_agent = Agents(agent.fullName, agent.firstName, agent.age, agent.classifiction, agent.phone)
        with Session(engine) as session:
            session.add(new_agent)
            session.commit()
            session.refresh(new_agent)
            print(f"Greetings new Agent created in id: {agent.id} ")
