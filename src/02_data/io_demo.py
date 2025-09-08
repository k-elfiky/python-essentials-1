def to_celsius(f):
    return (f - 32) * 5/9

def main():
    name = "Learner"
    # Input commented out to stay non-interactive by default
    # name = input("Your name: ")
    temp_f = 77.0
    temp_c = to_celsius(temp_f)
    print(f"Hi {name}, {temp_f}°F is {temp_c:.1f}°C.")

if __name__ == "__main__":
    main()
