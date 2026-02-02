from flask import Blueprint,request,render_template
from eventSetup.utils.dbutilNew import query_meal,query_hotel,query_department
from eventSetup.utils.redisOperation import REDIS_CONN_PARAMS,TASK_QUEUE,RESULT_QUEUE,make_task_id,take_task_from_queue_hash,put_task_into_queue_hash
# from eventSetup.utils.redisOperation1 import make_task_id,put_task_into_queue_hash,take_task_from_queue_hash
rept = Blueprint("report", __name__)

@rept.route('/costOfEvent')
def costOfEvent():
    # receive meal and hotel count from database
    all_meal_registers = query_meal()
    meal_counts = len(all_meal_registers)
    all_hotel_registers = query_hotel()
    hotel_counts = len(all_hotel_registers)
    # put all data into redis queue
    tid = make_task_id()
    data = {"meal_counts":meal_counts,"hotel_counts":hotel_counts}
    put_task_into_queue_hash(REDIS_CONN_PARAMS,TASK_QUEUE,tid,data)
    # get data from task queue
    received_data = take_task_from_queue_hash(REDIS_CONN_PARAMS,TASK_QUEUE,tid)
    print(received_data)
    meal_counts1 = received_data["meal_counts"]
    hotel_counts1 = received_data["hotel_counts"]
    # do the calculation
    event_cost = 1000 * hotel_counts1 + 50 * meal_counts1
    # put result back to the result queue
    result_data = {"result": event_cost}
    put_task_into_queue_hash(REDIS_CONN_PARAMS,RESULT_QUEUE,tid,result_data)
    # take result from result queue
    received_result = take_task_from_queue_hash(REDIS_CONN_PARAMS,RESULT_QUEUE,tid)
    return {"event_cost":received_result,"status": "OK"}

@rept.route('/countOfMeal')
def countOfMeal():
    all_meal_registers = query_meal()
    meal_counts = len(all_meal_registers)
    print(meal_counts)
    meal_counts_dict = {"meal_counts":meal_counts,"status": "OK"}
    return meal_counts_dict

@rept.route('/countOfHotelRoom')
def countOfHotelRoom():
    all_hotel_registers = query_hotel()
    hotel_counts = len(all_hotel_registers)
    print(hotel_counts)
    hotel_counts_dict = {"hotel_counts": hotel_counts, "status": "OK"}
    return hotel_counts_dict

@rept.route('/departmentRegistration')
def departmentRegistration():
    return render_template("department.html")

@rept.route('/departmentCost',methods=["POST"])
def costOfDepartment():
    department_index = {1:"Electrical",2:"Industry",3:"System",4:"Mobility"}
    department = int(request.form.get("department"))
    department_registers = query_department(department)
    # put all data into redis queue
    tid = make_task_id()
    data = {"department_registers": department_registers}
    put_task_into_queue_hash(REDIS_CONN_PARAMS, TASK_QUEUE, tid, data)
    # get data from task queue
    received_data = take_task_from_queue_hash(REDIS_CONN_PARAMS, TASK_QUEUE, tid)
    print(received_data)
    department_registers1 = received_data["department_registers"]
    # do the calculation
    meal_couts = 0
    hotel_counts = 0
    for reg in department_registers1:
        meal_couts += reg[2]
        hotel_counts += reg[3]
    cost_of_department = 50 * meal_couts + 1000 * hotel_counts

    # put result back to the result queue
    result_data = {"result": cost_of_department}
    put_task_into_queue_hash(REDIS_CONN_PARAMS, RESULT_QUEUE, tid, result_data)
    # take result from result queue
    received_result = take_task_from_queue_hash(REDIS_CONN_PARAMS, RESULT_QUEUE, tid)

    return {f"Cost of {department_index[department]}: ":received_result,"status":"OK"}

