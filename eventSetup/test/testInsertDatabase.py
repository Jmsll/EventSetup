from sqlalchemy import create_engine
from eventSetup.utils.dbOperation import creatDB,event,insertData
#engine
from faker import Faker
engine = create_engine('sqlite:///newEvent.db',echo=True)
creatDB(engine)
fake = Faker()
fake_name = fake.name()
print(fake_name)
RegistInfo = event(name=fake_name,meal=True,hotel=False,department=1)
insertData(engine,RegistInfo)

