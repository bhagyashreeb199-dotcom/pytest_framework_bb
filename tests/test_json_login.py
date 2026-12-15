import json
from pages.json_login_page import JsonLoginPage

def test_json_login_page(browser):

    with open("test_data/login_data.json", "r") as file:    # open json file into read mode
        data = json.load(file)  # convert its content into python dictionary
        # data    - store the dictionary

    login_page = JsonLoginPage(browser)
    browser.get("https://the-internet.herokuapp.com/login?utm_source=chatgpt.com")

    login_page.enter_username(data["username"])
    login_page.enter_password(data["password"])
    login_page.click_login()

    actual_message = login_page.get_success_message()
    assert data["expected_result"] in actual_message

