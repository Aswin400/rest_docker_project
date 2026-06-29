import requests

student_id = int(input('WHat the id number? \n'))
url_point = f" http://127.0.0.1:8000/sub/{student_id}/"
before_response = requests.get(url_point)
print(before_response.json())

try : 
    url_point_delete = f" http://127.0.0.1:8000/sub/{student_id}/delete/"
    delete_response = requests.delete(url_point_delete)
    print(delete_response.status_code)
except ValueError : 
    print('None')