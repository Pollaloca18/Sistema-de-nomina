import pytest 
from payroll_system import *  # Asume el nombre del archivo principal es payroll_system.py

def test_salaried_employee():
    emp = SalariedEmployee("Test", 1, 6, 5000000)
    assert emp.calculate_gross_salary() == 5500000
    assert emp.calculate_net_salary() == 5280000
    assert emp.calculate_benefits() == 1000000

def test_hourly_employee():
    emp = HourlyEmployee("Test", 2, 2, 10000, 45, True)
    assert emp.calculate_gross_salary() == 475000
    assert emp.calculate_net_salary() == 456000
    assert emp.calculate_benefits() == 9500

def test_commission_employee():
    emp = CommissionEmployee("Test", 3, 3, 2000000, 0.05, 25000000)
    assert emp.calculate_gross_salary() == 4000000
    assert emp.calculate_net_salary() == 3840000
    assert emp.calculate_benefits() == 1000000

def test_temporary_employee():
    emp = TemporaryEmployee("Test", 4, 1, 3000000)
    assert emp.calculate_gross_salary() == 3000000
    assert emp.calculate_net_salary() == 2880000
    assert emp.calculate_benefits() == 0

def test_validations():
    with pytest.raises(ValueError):
        HourlyEmployee("Test", 5, 1, 10000, -5)
    with pytest.raises(ValueError):
        CommissionEmployee("Test", 6, 1, 1000000, 0.1, -100)