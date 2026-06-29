import requests

url_point = " http://127.0.0.1:8000/sub/create/"

data = {
    'name' : 'balan kalans',
    'age' : 12,
    'gmail' : 'bkalan@gmail.com'
}

get_response = requests.post(url_point,json=data)
print(get_response.json())
print(get_response.status_code)