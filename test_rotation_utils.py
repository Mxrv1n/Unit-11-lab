"""
Program: test_rotation_utils.py
Author: Marvin Perez
Date: April 1 2026
Purpose: pytest suite to verify the adjust_rotation function in rotation_utils.py
"""
import pytest
from rotation_utils import adjust_rotation  
def test_adjust_rotation100():
    assert adjust_rotation(100) == 100

def test_adjust_rotation460():
    assert adjust_rotation(460) == 100

def test_adjust_rotation_820():
    assert adjust_rotation(820) == 100

def test_adjust_rotation_negative100():
    assert adjust_rotation(-100) == 260

def test_adjust_rotation_negative460():
    assert adjust_rotation(-460) == 260

def test_adjust_rotation_negative820():
    assert adjust_rotation(-820) == 260

def test_adjust_rotation_nonnumericinput():
    with pytest.raises(TypeError):
        adjust_rotation("not a number")

def test_adjust_rotation_zero():
    assert adjust_rotation(0) == 0

def test_adjust_rotation_360():
    assert adjust_rotation(360) == 0

def test_adjust_rotation_720():
    assert adjust_rotation(720) == 0
    
def test_adjust_rotation_float():
    assert adjust_rotation(100.5) == 100.5