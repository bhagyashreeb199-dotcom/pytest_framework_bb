def test_login_page(open_login_page):
    heading = open_login_page.find_element("tag name", "h2").text
    print("Page Heading: ", heading)
    assert heading == "Login Page"
