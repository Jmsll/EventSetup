from eventSetup.utils.redisOperation import make_task_id,REDIS_CONN_PARAMS,RESULT_QUEUE,TASK_QUEUE,put_task_into_queue_hash,take_task_from_queue_hash


tid = make_task_id()
task_data = "abc"
put_task_into_queue_hash(REDIS_CONN_PARAMS,TASK_QUEUE,tid,task_data)
result_data = "cba"
put_task_into_queue_hash(REDIS_CONN_PARAMS,RESULT_QUEUE,tid,result_data)
retrieved_task = take_task_from_queue_hash(REDIS_CONN_PARAMS,TASK_QUEUE,tid)

print("Host:",REDIS_CONN_PARAMS['host'])
print("Retrieved task: ",retrieved_task)