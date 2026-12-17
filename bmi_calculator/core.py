"""Core BMI calculations and classification.

The adult categories follow commonly used WHO BMI thresholds.
BMI is a screening measure, not a diagnosis.
"""
from dataclasses import dataclass

@dataclass(frozen=True)
class BMIResult:
    value: float
    category: str
    healthy_weight_range: tuple[float, float]

def calculate_bmi(weight_kg: float, height_cm: float) -> BMIResult:
    """Calculate BMI from kilograms and centimeters."""
    if not isinstance(weight_kg, (int, float)) or not isinstance(height_cm, (int, float)):
        raise TypeError("Weight and height must be numeric.")
    if weight_kg <= 0:
        raise ValueError("Weight must be greater than zero.")
    if height_cm <= 0:
        raise ValueError("Height must be greater than zero.")
    if weight_kg > 500:
        raise ValueError("Please enter a realistic weight (up to 500 kg).")
    if not 50 <= height_cm <= 300:
        raise ValueError("Height must be between 50 and 300 cm.")

    height_m = height_cm / 100
    bmi = weight_kg / (height_m ** 2)
    if bmi < 18.5:
        category = "Underweight"
    elif bmi < 25:
        category = "Normal weight"
    elif bmi < 30:
        category = "Overweight"
    elif bmi < 35:
        category = "Obesity class I"
    elif bmi < 40:
        category = "Obesity class II"
    else:
        category = "Obesity class III"

    low = 18.5 * height_m ** 2
    high = 24.9 * height_m ** 2
    return BMIResult(round(bmi, 1), category, (round(low, 1), round(high, 1)))
