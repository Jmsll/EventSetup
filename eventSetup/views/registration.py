from flask import Blueprint, render_template,request
from eventSetup.utils.checkBoxConvert import checkboxConvertToInt
from eventSetup.utils.dbutilNew import delete_one_record,query_all,create_table,query_one, insert_record,update_one_record

reg = Blueprint("registration", __name__)

@reg.route('/newRegistration',methods=["POST","GET"])
def newRegistration():
    if request.method == "GET":
        return render_template("registration.html")
    name = request.form.get("name")
    meal = checkboxConvertToInt(request.form.get("meal"))
    hotel = checkboxConvertToInt(request.form.get("hotel"))
    department = int(request.form.get("department"))
    print(name,meal,hotel,department)
    print(type(name),type(meal),type(hotel),type(department))
    print(query_one(name))
    create_table()
    if not query_one(name):
        insert_record(name,meal,hotel,department)
        print(f"Registration {name} success!")
    else:
        print("Register exist!update the information")
        update_one_record(name, meal, hotel, department)
        print("Inforation update success!")
    query_one(name)
    # query_all()
    return render_template("registration.html")

@reg.route('/modifyExist',methods=["GET","POST"])
def modifyExist():
    if request.method == "GET":
        return render_template("modify.html")
    name = request.form.get("name")
    meal = checkboxConvertToInt(request.form.get("meal"))
    hotel = checkboxConvertToInt(request.form.get("hotel"))
    department = int(request.form.get("department"))
    print(name,meal,hotel,department)
    print(type(name),type(meal),type(hotel),type(department))
    print(query_one(name))
    create_table()
    if query_one(name):
        update_one_record(name, meal, hotel, department)
        print(f"{name} Information update success!")
        query_one(name)
    else:
        print(f"The register {name} is not exist!")

    return render_template("modify.html")

@reg.route('/delete',methods=["GET","POST"])
def delete():
    if request.method == "GET":
        return render_template("delete.html")
    name = request.form.get("name")

    create_table()
    if query_one(name):
        delete_one_record(name)
        print(f"{name} delete success!")

    return render_template("delete.html")

@reg.route('/checkExistRegistration',methods=["GET","POST"])
def checkExistRegistration():
    if request.method == "GET":
        return render_template("checkOne.html")
    name = request.form.get("name")

    create_table()
    if query_one(name):
        query_one(name)
    else:
        print(f"register {name} does not exist!")
    return render_template("checkOne.html")