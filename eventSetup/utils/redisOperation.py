import json
import uuid
import redis


REDIS_CONN_PARAMS = {
    "host": "127.0.0.1",
    # "host": 'localhost',
    "port": 6379,
    # "password": "123",
    "encoding": "utf-8",
    "decode_responses": True
}
# print("Host:", REDIS_CONN_PARAMS['host'], type(REDIS_CONN_PARAMS['host']))

TASK_QUEUE = "data_hash"
RESULT_QUEUE = "result"

def put_task_into_queue_hash(connection_params,task_queue,task_tid,task_data):
    conn = redis.Redis(**connection_params)
    task_json = json.dumps(task_data)
    conn.hset(task_queue,task_tid,task_json)
    print(f"Task added to queue: {task_data}")
def make_task_id():
    return str(uuid.uuid4())
def take_task_from_queue_hash(connection_params, task_queue, task_id):
    """从Redis哈希队列中取出指定ID的任务"""
    conn = redis.Redis(**connection_params)
    try:
        task_json = conn.hget(task_queue, task_id)
        if task_json:
            conn.hdel(task_queue,task_id)
            return json.loads(task_json)
        return None
    except Exception as e:
        print(f"Error retrieving task from hash: {e}")
        return None




