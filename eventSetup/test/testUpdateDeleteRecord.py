from sqlalchemy import create_engine
from eventSetup.utils.dbOperation import creatDB,event,insertData,updateRecord,queryOne,DeleteRecord,queryDepartment,queryAll
from sqlalchemy.pool import QueuePool
engine = create_engine('sqlite:///newEvent.db',echo=False)
# engine = create_engine(
#     'sqlite:///../event.db',
#     poolclass=QueuePool,
#     pool_size=5,
#     max_overflow=10,
#     pool_timeout=30,
#     pool_recycle=1800
# )
creatDB(engine)
RegistInfo = event(name="cba",meal=True,hotel=True,department=1)
insertData(engine,RegistInfo)

updateRecord(event,"cba",meal=False,hotel=False,department=3)

DeleteRecord(event,"cba")

queryAll(event)

queryDepartment(event,department=1)

queryOne(event,name='ttt')