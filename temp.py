# temperature_alert.py

def get_temperature_status(celsius):
    if celsius < 15:
        return "Cold"
    elif 15 <= celsius <= 30:
        return "Normal"
    else:
        return "Hot"

def main():
    celsius = float(input("Enter temperature in °C: "))
    status = get_temperature_status(celsius)
    print(f"Temperature: {celsius}°C")
    print(f"Status: {status}")

if __name__ == "__main__":
    main()
    