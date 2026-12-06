
import json
user_data ={
    "name":"Emmy",
    "Class":"IT A",
    "Courses":{
        "Math":"JMV",
        "Python": "Vedaste"
    }
}

json_data = json.dumps(user_data,indent=3)
print(json_data)