print("Starting CI/CD Test App...")

def divide(a, b):
    return a / b

# This will FAIL - dividing by zero
result = divide(10, 0)
print(f"Result: {result}")
print("Build Successful!")