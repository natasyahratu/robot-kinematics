import math

import pytest

from diffdrive.kinematics import odometry_from_ticks

R = 0.05  # jari-jari roda (m)
L = 0.30  # jarak antar-roda (m)
TPR = 360  # tick per putaran


def test_odometri_maju_lurus():
    d, dth = odometry_from_ticks(TPR, TPR, TPR, R, L)
    assert d == pytest.approx(2 * math.pi * R)
    assert dth == pytest.approx(0.0)


def test_odometri_putar_di_tempat():
    d, dth = odometry_from_ticks(-TPR, TPR, TPR, R, L)
    assert d == pytest.approx(0.0)
    assert dth == pytest.approx(4 * math.pi * R / L)


def test_odometri_parameter_tidak_valid():
    with pytest.raises(ValueError):
        odometry_from_ticks(10, 10, 0, R, L)
