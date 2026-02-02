from sqlalchemy import create_engine,Boolean,Column,Integer,String
from sqlalchemy.orm import sessionmaker,declarative_base
import os
# import sqlite3
# from dbutils.pooled_db import PooledDB
# from sqlalchemy.pool import QueuePool
# # 使用dbutils创建连接池
# pool = PooledDB(
#     creator=sqlite3,
#     maxconnections=5,
#     mincached=2,
#     maxcached=3,
#     blocking=True,
#     autocommit=False,
#
# )

# from sqlalchemy import create_engine

# 确保目录存在
db_path = '../test/newEvent.db'
db_dir = os.path.dirname(db_path)
if not os.path.exists(db_dir):
    os.makedirs(db_dir)

# 创建引擎
engine = create_engine(f'sqlite:///{db_path}')

Base = declarative_base()

class event(Base):
    __tablename__ = 'registers'
    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String(30), unique=True, nullable=False)
    meal = Column(Boolean, default=True)
    hotel = Column(Boolean, default=False)
    department = Column(Integer)

# engine = create_engine('sqlite:///newEvent.db',echo=True)
# engine = create_engine('sqlite:///eventSetup/test/newEvent.db',echo=True)
def creatDB(engine):
    Base.metadata.create_all(bind=engine)

# Session = sessionmaker(bind=engine)
# session = Session()

def insertData(engine,RegistInfo):
    Session = sessionmaker(bind=engine)
    session = Session()
    session.add(RegistInfo)
    session.commit()
    session.close()

def insertMultiRecord(engine,manyRegistInfo):
    Session = sessionmaker(bind=engine)
    session = Session()
    session.add_all(manyRegistInfo)
    session.commit()
    session.close()
def updateRecord(RegistInfo,name,meal,hotel,department):
    Session = sessionmaker(bind=engine)
    session = Session()
    register = session.query(RegistInfo).filter(RegistInfo.name == name).first()
    if register:
        register.meal = meal
        register.hotel = hotel
        register.department = department

        session.commit()
        print("update success!")
    else:
        print("the register is not exist!")
    session.close()


def DeleteRecord(RegistInfo, name):
    Session = sessionmaker(bind=engine)
    session = Session()
    register = session.query(RegistInfo).filter(RegistInfo.name == name).first()
    if register:
        session.delete(register)
        session.commit()
        print("delete success!")
    else:
        print("the register is not exist!")
    session.close()

def queryAll(RegistInfo):
    Session = sessionmaker(bind=engine)
    session = Session()
    all_register = session.query(RegistInfo).all()
    for regist in all_register:
        print(f"id: {regist.id}, name: {regist.name}, meal: {regist.meal}, hotel: {regist.hotel}, department: {regist.department}")

def queryDepartment(RegistInfo,department):
    Session = sessionmaker(bind=engine)
    session = Session()
    department_register = session.query(RegistInfo).filter(RegistInfo.department == department).all()
    for regist in department_register:
        print(f"id: {regist.id}, name: {regist.name}, meal: {regist.meal}, hotel: {regist.hotel}, department: {regist.department}")

def queryOne(RegistInfo,name):
    Session = sessionmaker(bind=engine)
    session = Session()
    regist = session.query(RegistInfo).filter(RegistInfo.name == name).first()

    print(f"id: {regist.id}, name: {regist.name}, meal: {regist.meal}, hotel: {regist.hotel}, department: {regist.department}")