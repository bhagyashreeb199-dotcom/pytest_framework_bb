import json  #helps to read and work with json file , we want to retrieve the data from login_data.json

def test_read_login_data():
    with open("test_data/login_data.json", "r") as file:
        data = json.load(file)

    print(data)

    print(data["username"])
    print(data["password"])
    print(data["expected_result"])

