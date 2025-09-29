import ctypes
import os

# Path of the current file (softfloat_wrapper.py)
_here = os.path.dirname(__file__)
lib_path = os.path.join(_here, "libsoftfloat_wrapper.so")

# Load the shared library
lib = ctypes.CDLL(lib_path)

# Python representation of float16_t
class float16_t(ctypes.Structure):
    _fields_ = [("v", ctypes.c_uint16)]

# Define argument and return types for f16_add_wrapper
lib.f16_add_wrapper.argtypes = [float16_t, float16_t]
lib.f16_add_wrapper.restype = float16_t

# Define the argument and return types for f16_sub_wrapper
lib.f16_sub_wrapper.argtypes = [float16_t, float16_t]
lib.f16_sub_wrapper.restype = float16_t

# Define the argument and return types for f16_mul_wrapper
lib.f16_mul_wrapper.argtypes = [float16_t, float16_t]
lib.f16_mul_wrapper.restype = float16_t

# Define the argument and return types for f16_div_wrapper
lib.f16_div_wrapper.argtypes = [float16_t, float16_t]
lib.f16_div_wrapper.restype = float16_t

# Define the argument and return types for f16_sqrt_wrapper
lib.f16_sqrt_wrapper.argtypes = [float16_t]
lib.f16_sqrt_wrapper.restype = float16_t
