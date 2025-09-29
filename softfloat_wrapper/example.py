import numpy as np
import softfloat_wrapper as sf

# Input values (float64 or double precision)
a = np.float64(15)
b = np.float64(13.32)

# Numerical conversion to 16-bit floating point precision
a16 = a.astype(np.float16)
b16 = b.astype(np.float16)

# Convert to softfloat format
a16_sf = sf.float16_t(v=np.frombuffer(a16.tobytes(), dtype=np.uint16)[0])
b16_sf = sf.float16_t(v=np.frombuffer(b16.tobytes(), dtype=np.uint16)[0])

# Perform each methematical operation from the softfloat library
sum16_sf = sf.lib.f16_add_wrapper(a16_sf, b16_sf)   # Addition
diff16_sf = sf.lib.f16_sub_wrapper(a16_sf, b16_sf)  # Subtraction
prod16_sf = sf.lib.f16_mul_wrapper(a16_sf, b16_sf)  # Multiplication
quot16_sf = sf.lib.f16_div_wrapper(a16_sf, b16_sf)  # Division
sqrt16_sf = sf.lib.f16_sqrt_wrapper(a16_sf)         # Square Root

# Convert from softfloat format back to numpy
sum16 = np.frombuffer(np.uint16(sum16_sf.v).tobytes(), dtype=np.float16)[0]
diff16 = np.frombuffer(np.uint16(diff16_sf.v).tobytes(), dtype=np.float16)[0]
prod16 = np.frombuffer(np.uint16(prod16_sf.v).tobytes(), dtype=np.float16)[0]
quot16 = np.frombuffer(np.uint16(quot16_sf.v).tobytes(), dtype=np.float16)[0]
sqrt16 = np.frombuffer(np.uint16(sqrt16_sf.v).tobytes(), dtype=np.float16)[0]

# Numerical conversion back to float64 or double precision for printing
d_sum16 = sum16.astype(np.float64)
d_diff16 = diff16.astype(np.float64)
d_prod16 = prod16.astype(np.float64)
d_quot16 = quot16.astype(np.float64)
d_sqrt16 = sqrt16.astype(np.float64)

# Print the input values
print(f"\na = {a:.17f}, a16 = {a16:.17f}")
print(f"b = {b:.17f}, a16 = {b16:.17f}\n")


# Print the results
print("--- ADDITION ----------------------------------------")
print(f"a + b \t\t\t\t{a + b:.17f}")
print(f"float16 addition \t\t{d_sum16:.17f}\n")

print("--- SUCTRACTION -------------------------------------")
print(f"a - b \t\t\t\t{a - b:.17f}")
print(f"float16 subtraction \t\t{d_diff16:.17f}\n")

print("--- MULTIPLICATION ----------------------------------")
print(f"a * b \t\t\t\t{a * b:.17f}")
print(f"float16 multiplication \t\t{d_prod16:.17f}\n")

print("--- DIVISION ----------------------------------------")
print(f"a / b \t\t\t\t{a / b:.17f}")
print(f"float16 division \t\t{d_quot16:.17f}\n")

print("--- SQUARE ROOT -------------------------------------")
print(f"sqrt(a) \t\t\t{a ** 0.5:.17f}")
print(f"float16 square root \t\t{d_sqrt16:.17f}\n")
