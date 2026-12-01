from geo_lattice.core import lattice, place, cell_at


def test_place_and_query():
    assert lattice(10, 10)["ok"]
    place(3, 4, "石")
    place(3, 4, "木")
    assert cell_at(3, 4)["items"] == ["石", "木"]
    assert cell_at(0, 0)["items"] == []


def test_out_of_bounds():
    lattice(5, 5)
    assert not place(9, 9, "x")["ok"]
    assert not cell_at(-1, 0)["ok"]
