from user_service import UserService


def test_add_user():
    service = UserService()
    service.add_user("Bisma")
    assert service.total_users() == 1


def test_user_exists():
    service = UserService()
    service.add_user("Bisma")
    assert service.user_exists("Bisma") is True


def test_remove_user():
    service = UserService()
    service.add_user("Ali")
    assert service.remove_user("Ali") is True