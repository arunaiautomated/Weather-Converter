# ===== Weather Temperature Converter =====

def is_valid_unit(unit):
    """Check if the entered temperature unit is valid"""
    return unit in ['C', 'F', 'K']


def is_above_absolute_zero(value, unit):
    """Ensure temperature is physically possible (above absolute zero)"""
    if unit == 'C' and value < -273.15:
        return False
    elif unit == 'F' and value < -459.67:
        return False
    elif unit == 'K' and value < 0:
        return False
    return True


def convert_temperature(value, current_unit, target_unit):
    """Converts temperature between Celsius, Fahrenheit, and Kelvin"""

    # Convert input to Celsius first
    if current_unit == 'C':
        celsius = value
    elif current_unit == 'F':
        celsius = (value - 32) * 5/9
    elif current_unit == 'K':
        celsius = value - 273.15
    else:
        return None

    # Convert from Celsius to target unit
    if target_unit == 'C':
        return celsius
    elif target_unit == 'F':
        return (celsius * 9/5) + 32
    elif target_unit == 'K':
        return celsius + 273.15
    else:
        return None


def get_weather_advice(celsius_temp):
    """Provides basic weather advice based on Celsius temperature"""
    if celsius_temp < 0:
        return "Brrr! It's freezing cold. Dress warmly!"
    elif 0 <= celsius_temp < 15:
        return "Chilly weather! A light jacket would help."
    elif 15 <= celsius_temp < 25:
        return "Nice and pleasant outside."
    elif 25 <= celsius_temp < 35:
        return "It’s quite warm! Stay hydrated."
    else:
        return "It's very hot! Stay indoors and drink plenty of water."


# ==== Main Program ====
print("===== Weather Temperature Converter =====")

try:
    value = float(input("Enter temperature value: "))
    current_unit = input("Enter current unit (C/F/K): ").upper()
    target_unit = input("Enter target unit (C/F/K): ").upper()

    # Step 1: Validate units
    if not (is_valid_unit(current_unit) and is_valid_unit(target_unit)):
        print("❌ Invalid unit entered. Please use only C, F, or K.")
    # Step 2: Check absolute zero
    elif not is_above_absolute_zero(value, current_unit):
        print(f"❌ Invalid temperature! {value}{current_unit} is below absolute zero.")
    else:
        converted_value = convert_temperature(value, current_unit, target_unit)
        print(f"\nConverted Temperature: {converted_value:.2f}°{target_unit}")

        # Convert to Celsius for advice logic
        if current_unit == 'C':
            celsius = value
        elif current_unit == 'F':
            celsius = (value - 32) * 5/9
        elif current_unit == 'K':
            celsius = value - 273.15

        advice = get_weather_advice(celsius)
        print(f"Weather Advice: {advice}")

except ValueError:
    print("❌ Please enter a valid numeric temperature value.")
