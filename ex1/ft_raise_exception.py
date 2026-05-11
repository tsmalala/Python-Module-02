#!/usr/bin/env python3
def input_temperature(temp_str: str) -> int:
    number = int(temp_str)
    try:
        if number > 40:
            raise ValueError(f"Caught input_temperature error: {number}°C"
                             f" is too hot for plants (max 40°C)\n")
        elif number < 0:
            raise ValueError(f"Caught input_temperature error: {number}°C"
                             f" is too cold for plants (min 0°C)\n")
    except ValueError as exception:
        print(exception)
    return number


def test_temperature() -> None:
    num = ["25", "abc", "100", "-50"]
    for i in num:
        try:
            print(f"Input data is '{i}'°C")
            input_temp = input_temperature(i)
            if (input_temp >= 0 and input_temp <= 40):
                print(f"Temperature is now {i}°C\n")
        except ValueError as e:
            print(f"Caught input_temperature error: {e}\n")


if __name__ == "__main__":
    print("=== Garden Temperature Checker ===\n")
    test_temperature()
    print("All tests completed - program didn't crash!")
