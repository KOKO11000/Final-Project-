from sqlmodel import SQLModel, create_engine,select,Field,Session, text
from agent import Agents

engine = create_engine("mysql+mysqlconnector://root:@localhost/project", echo=True)


class Terrorist(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    fullName: str | None =  Field(title=True)
    firstName: str | None = Field(default=True)
    age: int |None = None
    riskLevel: str = Field(default=True)
    location: str | None 
    responsAgent: str = Field(default="poses a risk",foreign_key=Agents.id)


    def create_db_and_tables():
        SQLModel.metadata.create_all(engine)
        print("start engine...")


    def add_to_database(terrorist):
        new_agent = Terrorist(terrorist.fullName, terrorist.firstName, terrorist.age, terrorist.classifiction, terrorist.phone)
        with Session(engine) as session:
            session.add(new_agent)
            session.commit()
            session.refresh(new_agent)
            print(f"Greetings new Terrorist created in id: {terrorist.id} full name: {terrorist.fullName} ")
