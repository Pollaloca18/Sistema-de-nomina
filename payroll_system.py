from abc import ABC, abstractmethod

# Clase abstracta base para todos los empleados, siguiendo principios SOLID (Single Responsibility, Open/Closed, etc.)
class Employee(ABC):
    """
    Clase abstracta que representa a un empleado genérico.
    Define métodos para calcular salario bruto, deducciones, salario neto y beneficios.
    """
    def __init__(self, name, id, years_in_company):
        self.name = name
        self.id = id
        self.years_in_company = years_in_company

    @abstractmethod
    def calculate_gross_salary(self):
        """Calcula el salario bruto según el tipo de empleado."""
        pass

    def calculate_deductions(self, gross):
        """Calcula las deducciones obligatorias (4% para Seguro Social y Pensión)."""
        return gross * 0.04  # ARL no especificado, asumimos solo 4%

    def calculate_net_salary(self):
        """Calcula el salario neto: bruto - deducciones, asegurando no sea negativo."""
        gross = self.calculate_gross_salary()
        ded = self.calculate_deductions(gross)
        net = gross - ded
        return max(0, net)

    @abstractmethod
    def calculate_benefits(self):
        """Calcula los beneficios adicionales según el tipo de empleado."""
        pass

# Empleado Asalariado (permanente)
class SalariedEmployee(Employee):
    """
    Empleado con salario fijo mensual.
    Bono del 10% si tiene más de 5 años en la empresa.
    Beneficios: Bono de alimentación de $1.000.000.
    """
    def __init__(self, name, id, years_in_company, fixed_salary):
        super().__init__(name, id, years_in_company)
        self.fixed_salary = fixed_salary

    def calculate_gross_salary(self):
        bonus = self.fixed_salary * 0.1 if self.years_in_company > 5 else 0
        return self.fixed_salary + bonus

    def calculate_benefits(self):
        return 1000000  # Bono alimentación cubierto por la empresa

# Empleado por Horas
class HourlyEmployee(Employee):
    """
    Empleado pagado por horas trabajadas.
    Horas extras (>40) a 1.5x la tarifa.
    Beneficios: Fondo de ahorro (2% del salario) si >1 año y acepta.
    Validación: Horas no negativas.
    """
    def __init__(self, name, id, years_in_company, hourly_rate, hours_worked, accepts_fund=False):
        super().__init__(name, id, years_in_company)
        self.hourly_rate = hourly_rate
        self.hours_worked = hours_worked
        self.accepts_fund = accepts_fund
        if self.hours_worked < 0:
            raise ValueError("Las horas trabajadas no pueden ser negativas")

    def calculate_gross_salary(self):
        regular = min(40, self.hours_worked) * self.hourly_rate
        overtime = max(0, self.hours_worked - 40) * self.hourly_rate * 1.5
        return regular + overtime

    def calculate_benefits(self):
        if self.years_in_company > 1 and self.accepts_fund:
            return self.calculate_gross_salary() * 0.02
        return 0

# Empleado por Comisión (permanente)
class CommissionEmployee(Employee):
    """
    Empleado con salario base + comisión sobre ventas.
    Bono adicional del 3% si ventas > $20.000.000.
    Beneficios: Bono de alimentación de $1.000.000.
    Validación: Ventas no negativas.
    """
    def __init__(self, name, id, years_in_company, base_salary, commission_rate, sales):
        super().__init__(name, id, years_in_company)
        self.base_salary = base_salary
        self.commission_rate = commission_rate
        self.sales = sales
        if self.sales < 0:
            raise ValueError("Las ventas no pueden ser menores a $0")

    def calculate_gross_salary(self):
        commission = self.sales * self.commission_rate
        extra_bonus = self.sales * 0.03 if self.sales > 20000000 else 0
        return self.base_salary + commission + extra_bonus

    def calculate_benefits(self):
        return 1000000  # Bono alimentación cubierto por la empresa

# Empleado Temporal
class TemporaryEmployee(Employee):
    """
    Empleado con salario fijo mensual, contrato temporal.
    Sin bonos ni beneficios adicionales.
    """
    def __init__(self, name, id, years_in_company, fixed_salary):
        super().__init__(name, id, years_in_company)
        self.fixed_salary = fixed_salary

    def calculate_gross_salary(self):
        return self.fixed_salary

    def calculate_benefits(self):
        return 0

# Ejemplo de uso (puedes usarlo para probar o en el main)
if __name__ == "__main__":
    # Empleado Asalariado con >5 años
    sal = SalariedEmployee("Cristiano Ronaldo", 1, 6, 5000000)
    print(f"{sal.name} (Asalariado):")
    print(f"  Salario Bruto: ${sal.calculate_gross_salary():,.2f}")
    print(f"  Deducciones: ${sal.calculate_deductions(sal.calculate_gross_salary()):,.2f}")
    print(f"  Salario Neto: ${sal.calculate_net_salary():,.2f}")
    print(f"  Beneficios: ${sal.calculate_benefits():,.2f}\n")

    # Empleado por Horas con horas extras y fondo aceptado
    hour = HourlyEmployee("Lionel Messi ", 2, 2, 10000, 45, True)
    print(f"{hour.name} (Por Horas):")
    print(f"  Salario Bruto: ${hour.calculate_gross_salary():,.2f}")
    print(f"  Deducciones: ${hour.calculate_deductions(hour.calculate_gross_salary()):,.2f}")
    print(f"  Salario Neto: ${hour.calculate_net_salary():,.2f}")
    print(f"  Beneficios: ${hour.calculate_benefits():,.2f}\n")

    # Empleado por Comisión con ventas altas
    comm = CommissionEmployee("Kevin De Bruyne", 3, 3, 2000000, 0.05, 25000000)
    print(f"{comm.name} (Por Comisión):")
    print(f"  Salario Bruto: ${comm.calculate_gross_salary():,.2f}")
    print(f"  Deducciones: ${comm.calculate_deductions(comm.calculate_gross_salary()):,.2f}")
    print(f"  Salario Neto: ${comm.calculate_net_salary():,.2f}")
    print(f"  Beneficios: ${comm.calculate_benefits():,.2f}\n")

    # Empleado Temporal
    temp = TemporaryEmployee("Mamadou Sackho", 4, 1, 3000000)
    print(f"{temp.name} (Temporal):")
    print(f"  Salario Bruto: ${temp.calculate_gross_salary():,.2f}")
    print(f"  Deducciones: ${temp.calculate_deductions(temp.calculate_gross_salary()):,.2f}")
    print(f"  Salario Neto: ${temp.calculate_net_salary():,.2f}")
    print(f"  Beneficios: ${temp.calculate_benefits():,.2f}\n")