def relative(m, c=300000000):
    """Return the equivalent energy (E) in joules for a given mass (m) using E = mc²."""
    return m * (c**2)


print("E:", relative(int(input("m: "))))
