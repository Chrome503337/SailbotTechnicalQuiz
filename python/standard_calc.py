def bound_to_180(angle):
    """Bounds the provided angle between [-180, 180) degrees.

    e.g.)
        bound_to_180(135) = 135.0
        bound_to_180(200) = -160.0

    Args:
        angle (float): The input angle in degrees.

    Returns:
        float: The bounded angle in degrees.
    """
    return float((angle + 180) % 360 - 180)


def is_angle_between(first_angle, middle_angle, second_angle):
    """Determines whether an angle is between two other angles.

    e.g.)
        is_angle_between(0, 45, 90) = True
        is_angle_between(45, 90, 270) = False

    Args:
        first_angle (float): The first bounding angle in degrees.
        middle_angle (float): The angle in question in degrees.
        second_angle (float): The second bounding angle in degrees.

    Returns:
        bool: True when `middle_angle` is not in the reflex angle of `first_angle` and `second_angle`, false otherwise.
    """
    a1 = bound_to_180(first_angle)
    a2 = bound_to_180(second_angle)
    mid = bound_to_180(middle_angle)

    diff = (a2 - a1) % 360
    if diff > 180:
        a1, a2 = a2, a1
        diff = (a2 - a1) % 360

    diff_mid = (mid - a1) % 360

    if 0 <= diff_mid <= diff:
        return True
    return False
