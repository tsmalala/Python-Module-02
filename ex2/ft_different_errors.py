#!/usr/bin/env python3
def garden_operations(operation_number: int) -> None:
    if operation_number == 0:
        int('abc')
    elif operation_number == 1:
        10 / 0
    elif operation_number == 2:
        open("test.txt")
    elif operation_number == 3:
        "hello" + 4
    else:
        return


def test_error_types() -> None:
    for i in range(5):
        try:
            print(f"Testing operation {i}...")
            garden_operations(i)
        except ValueError as e:
            print(f"Caught ValueError:{e}")
        except ZeroDivisionError as e:
            print(f"Caught ZeroDivisionError:{e}")
        except FileNotFoundError as e:
            print(f"Caught FileNotFoundError:{e}")
        except TypeError as e:
            print(f"Caught TypeError:{e}")


if __name__ == "__main__":
    print("=== Garden Error Types Demo ===")
    test_error_types()
    print("Operation completed successfully")
    print("\nAll error types tested successfully!")
