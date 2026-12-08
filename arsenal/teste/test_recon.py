from arsenal.recon import adrese


def test_are_adrese_A():
    rez = adrese("example.com")
    assert rez["A"]