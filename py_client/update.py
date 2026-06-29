import requests

student_id = int(input('WHat the id number? \n'))
url_point = f" http://127.0.0.1:8000/sub/{student_id}/update/"
before_response = requests.get(url_point)
print(before_response.json())

data = {
    'name' : input('Name : '),
    'age' : int(input('Age : ')),
    'department' : input('Department : '),
    'gmail' : input('Gmail : ')
}

try : 

    url_point = f" http://127.0.0.1:8000/sub/{student_id}/update/"
    
    get_response = requests.put(url_point,json=data)
    print(get_response.json())
    print(get_response.status_code,get_response.status_code == 200 )
except : 
    print('None')