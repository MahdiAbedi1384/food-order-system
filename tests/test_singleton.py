from patterns.singleton import RestaurantManager


def test_single_instance():
    manager1 = RestaurantManager()
    manager2 = RestaurantManager()
    manager3 = RestaurantManager()

    assert manager1 is manager2
    assert manager1 is manager3
    assert manager2 is manager3
