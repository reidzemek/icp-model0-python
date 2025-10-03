import numpy as np
import softfloat_wrapper as sf

# Input values (float64 or double precision)
a = np.float64(15.0001)
b = np.float64(13.32)

# Numerical conversion to softfloat's float16 type
a16_sf = sf.float16_t(a.astype(np.float16))
b16_sf = sf.float16_t(b.astype(np.float16))

print(f"\n--- NumPy double precision arithmetic VS 16-bit floating point arithmetic " +
      f"using Berkeley SoftFloat ---\n")

# Print the input values
print(f"a   = {a:.17f}, "      + f"b   = {b:.17f}")
print(f"a16 = {a16_sf:.17f}, " + f"b16 = {b16_sf:.17f}\n")

# Print the results (automatically promoted to double precision for printing)
print("--- ADDITION ---")
print(f"a + b     = {a+b:.17f}")
print(f"a16 + b16 = {a16_sf+b16_sf:.17f}\n")

print("--- SUCTRACTION ---")
print(f"a - b     = {a - b:.17f}")
print(f"a16 - b16 = {a16_sf-b16_sf:.17f}\n")

print("--- MULTIPLICATION ---")
print(f"a * b     = {a * b:.17f}")
print(f"a16 * b16 = {a16_sf*b16_sf:.17f}\n")

print("--- DIVISION ---")
print(f"a / b     = {a / b:.17f}")
print(f"a16 / b16 = {a16_sf/b16_sf:.17f}\n")

print("--- NEGATION ---")
print(f"- a       = {-a:.17f}")
print(f"- a16     = {-a16_sf:.17f}\n")

print("--- SQUARE ROOT ---")
print(f"sqrt(a)   = {a ** 0.5:.17f}")
print(f"sqrt(a16) = {a16_sf.sqrt():.17f}\n")
