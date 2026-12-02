# import pytest   # import pytest library into python file
# from selenium import webdriver  # importing selenium webdriver module
#
# @pytest.fixture() #we are telling this function is fixture, provide its output to test function
# def browser():   # creating python function
#     driver = webdriver.Chrome()  # launch chrome
#
#     yield driver   #it tells here is the browser, give to test that requested this fixture
#
#     driver.quit()
def test_open_website(browser): #created test function
#Why did we write browser here? Because we need the browser created by our fixture.
#Pytest sees the parameter browser, searches for a fixture with that name, executes it, and provides its returned value at yield.
#That means the browser created in our fixture is now available inside this test function.
    browser.get("https://example.com")  # open website in chrome

    assert "Example Domain" in browser.title
#
# @pytest.fixture()
# def sample_data():
#     return "Hello Automation"
#
# def test_profile(sample_data):
#     print(sample_data)
#     assert sample_data == "Hello Automation"
#
# def test_logout(sample_data):
#     print(sample_data)
#
# # def test_profile():
# #     print("Profile test executed")
# #  def test_logout():
# #      print("Logout test executed")
# #
# # def test_addition():
# #     result = 10+20
# #     assert result == 30


