import requests, json, random

url = 'http://127.0.0.1:8000/'

userid = random.randint(11,100000)
taskid = random.randint(11,100000)

post_data = {"id": userid, "username": "abc", "password": "abc@123"}
patch_data = {"password": "update@123"}

task_post_data = {"id": taskid, "name": "abc", "description": "something", "status": "To do",
 "priority": "High", "userid":userid}

task_patch_data = {"status": "Done"}

get_response = requests.get(url+"/users/1")
print(get_response.status_code)
print(get_response.json())

post_response = requests.post(url+"/users", data = json.dumps(post_data))
print(post_response.status_code)
print(post_response.json())

patch_response = requests.patch(url+"/users/2", data = json.dumps(patch_data))
print(patch_response.status_code)
print(patch_response.json())

delete_response = requests.delete(url+"/users/"+str(userid))
print(delete_response.status_code)
print(delete_response.json())

get_response = requests.get(url+"/tasks/abc")
print(get_response.status_code)
print(get_response.json())

post_response = requests.post(url+"/tasks", data = json.dumps(task_post_data))
print(post_response.status_code)
print(post_response.json())

patch_response = requests.patch(url+"/tasks/3", data = json.dumps(task_patch_data))
print(post_response.status_code)
print(post_response.json())

delete_response = requests.delete(url+"/tasks/"+str(taskid))
print(delete_response.status_code)
print(delete_response.json())