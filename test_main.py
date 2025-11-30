import pytest 
from main import get_weather

def test_get_weather(mocker):
    #Mock requests.get
    mock_get = mocker.patch("main.requests.get")

    #set return values 
    mock_get.return_value.status_code = 200
    mock_get.return_value.json.return_value ={"temperature":25,"condition":"Sunny"}

    #call function
    result = get_weather("Dubai")

    #assertions
    assert result == {"temperature":25,"condition":"Sunny"}
    mock_get.assert_called_once_with("https://api.weather.com/v1/Dubai")
# from main import is_prime

# @pytest.mark.parametrize("num, expected",[
#     (1,False),
#     (2,True),
#     (3,True),
#     (4,False),
#     (17,True),
#     (18,False),
#     (19,True),
#     (25,False),
# ])

# def test_is_prime(num,expected):
#     assert is_prime(num) == expected
# import pytest 
# from main import UserManager

# @pytest.fixture
# def user_manager():
#     """Creates a fresh instance of UserManager before each test"""
#     return UserManager()

# def test_add_user(user_manager):
#     assert user_manager.add_user("john_doe","john@example.com") == True
#     assert user_manager.get_user("john_doe") == "john@example.com"

# def test_add_duplicate_user(user_manager):
#     user_manager.add_user("john_doe","john@example.com")
#     with pytest.raises(ValueError):
#         user_manager.add_user("john_doe","another@example.com")

# from main import add,divide
# import pytest

# def test_add():
#     assert add(2,3) == 5, "2+3 should be 5"