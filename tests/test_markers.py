import pytest

@pytest.mark.smoke
def test_login():
    print("Executing login test")
    assert True

@pytest.mark.regression
def test_profile():
    print("Executing profile test")
    assert True

@pytest.mark.smoke
def test_logout():
    print("Executing logout test")
    assert True

