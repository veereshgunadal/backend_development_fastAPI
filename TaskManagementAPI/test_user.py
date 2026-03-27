import requests, json

url = 'http://127.0.0.1:8000/'

def test_user_get():
    response = requests.get(url+"tasks/1")
    code = response.status_code
    assert code == 404
