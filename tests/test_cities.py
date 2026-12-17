from src.config import load_cities


def test_eight_cities_load():
    cities = load_cities()
    assert len(cities) == 8


def test_city_names_unique_and_expected():
    names = {c.name for c in load_cities()}
    assert names == {
        "Karachi",
        "Lahore",
        "Islamabad",
        "Faisalabad",
        "Multan",
        "Peshawar",
        "Quetta",
        "Sukkur",
    }


def test_all_cities_use_pakistan_timezone():
    assert all(c.timezone == "Asia/Karachi" for c in load_cities())
