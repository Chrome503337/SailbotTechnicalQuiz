from standard_calc import bound_to_180, is_angle_between


""" Tests for bound_to_180() """


def test_bound_basic1():
    assert bound_to_180(0) == 0
    assert bound_to_180(180) == -180
    assert bound_to_180(200) == -160
    assert bound_to_180(-190) == 170
    assert bound_to_180(750) == 30


""" Tests for is_angle_between() """


def test_between_basic1():
    assert is_angle_between(0, 1, 2)
    assert not is_angle_between(0, 3, 2) 
    assert is_angle_between(170, -175, -160)
    assert not is_angle_between(-170, 170, -160)
    assert not is_angle_between(45, 90, 270)
    assert is_angle_between(45, 50, 60)
    assert is_angle_between(405, 410, 420)
    assert is_angle_between(60, 50, 45)
    assert is_angle_between(0, 0, 0)