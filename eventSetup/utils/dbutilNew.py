from dbutils.pooled_db import PooledDB
import sqlite3,os
from eventSetup.utils.dbOperation import engine
# db_path = '../test/newEvent.db'
db_path = './eventSetup/test/newEvent.db'
db_dir = os.path.dirname(db_path)
if not os.path.exists(db_dir):
    os.makedirs(db_dir)
# pool config
pool = PooledDB(
    creator=sqlite3,
    # database='../newEvent.db',
    # database='eventSetup/test/newEvent.db',
    database=db_path,
    check_same_thread=False,
    maxcached=5,
    mincached=2,
    maxconnections=5,
    blocking=True,
    autocommit=False
)

# use pool to create table
def use_pool(sql,paras=None):
    conn = pool.connection()
    cursor = conn.cursor()
    try:
        if paras:
            cursor.execute(sql,paras)
        else:
            cursor.execute(sql)
        if sql.strip().upper().startswith("SELECT"):
            result = cursor.fetchall()
            return result
        else:
            conn.commit()
            return None
    except Exception as e:
        print(f"Error: {e}")
        conn.rollback()
    finally:
        cursor.close()
        conn.close()

def create_table():
    sql = """
            CREATE TABLE IF NOT EXISTS registers (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name STRING(30) UNIQUE NOT NULL,
                meal BOOLEAN DEFAULT TRUE,
                hotel BOOLEAN DEFAULT FALSE,
                department INTEGER
            )
    """
    use_pool(sql)
    print(f"create table registers success")

def insert_record(name, meal, hotel, department):
    sql = "INSERT INTO registers(name, meal, hotel, department) VALUES (?, ?, ?, ?)"
    use_pool(sql, (name, meal, hotel, department))
    print(f"insert {name} success")

def delete_one_record(name):
    sql = "DELETE FROM registers WHERE name = ?"
    use_pool(sql,(name,))
    print(f"Delete record {name} success!")

def update_one_record(name,meal,hotel,department):
    sql = f"UPDATE registers SET meal = ?, hotel = ?, department = ? WHERE name = ?"
    use_pool(sql, (meal,hotel,department,name))
    print(f"update {name} success!")

def query_all():
    sql = "SELECT * FROM registers"
    result = use_pool(sql)
    if result is not None:
        for res in result:
            print(res)
        # print(type(result))
    else:
        print("No result or error occurred")
    return result

def query_one(name):
    sql = "SELECT * FROM registers WHERE name = ?"
    result = use_pool(sql,(name,))
    if result is not None:
        for res in result:
            print(f"Information {name}",res)
        # print(type(result))
    else:
        print("No result or error occurred")
        return None
    return result

def query_meal():
    sql = "SELECT * FROM registers WHERE meal = ?"
    result = use_pool(sql, (1,))
    print(result)
    return result

def query_hotel():
    sql = "SELECT * FROM registers WHERE hotel = ?"
    result = use_pool(sql, (1,))
    print(result)
    return result

def query_department(department):
    sql = "SELECT * FROM registers WHERE department = ?"
    result = use_pool(sql, (department,))
    print(result)
    return result