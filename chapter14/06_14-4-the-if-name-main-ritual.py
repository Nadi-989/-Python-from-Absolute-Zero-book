"""Chapter 14: Modules and pip — Standing on Shoulders
14.4 The if __name__ == "__main__" Ritual

Example from "Python from Absolute Zero".
"""

def c_to_f(celsius):
    return celsius * 9 / 5 + 32

def main():
    print("Quick self-test:", c_to_f(100))

if __name__ == "__main__":
    main()
