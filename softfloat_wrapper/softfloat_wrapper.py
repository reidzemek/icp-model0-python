import ctypes
import os
import numpy as np

# Path of the current file (softfloat_wrapper.py)
_here = os.path.dirname(__file__)
lib_path = os.path.join(_here, "libsoftfloat_wrapper.so")

# Load the shared library
lib = ctypes.CDLL(lib_path)

# Python representation of float16_t
class float16_t(ctypes.Structure):
    
    _fields_ = [("v", ctypes.c_uint16)]

    def __init__(self, np_float16):
        if not (isinstance(np_float16, np.float16) or isinstance(np_float16)):
            raise TypeError(f"Expected np.float16 or np.uint16, got {type(np_float16)}")
        if not np.isscalar(np_float16):
            raise TypeError("Expected a scalar np.float16, not an array or sequence")
        self.v = np_float16.view(np.uint16)

    def __add__(self, other):
        if isinstance(other, float16_t):
            return lib.f16_add_wrapper(self, other)
        return NotImplemented
    
    def __sub__(self, other):
        if isinstance(other, float16_t):
            return lib.f16_sub_wrapper(self, other)
        return NotImplemented
    
    def __mul__(self, other):
        if isinstance(other, float16_t):
            return lib.f16_mul_wrapper(self, other)
        return NotImplemented
    
    def __truediv__(self, other):
        if isinstance(other, float16_t):
            return lib.f16_div_wrapper(self, other)
        return NotImplemented

    def __neg__(self):
        zero = float16_t(np.float16(0))
        return zero - self

    def sqrt(self):
        return lib.f16_sqrt_wrapper(self)
    
    def to_numpy(self):
        return np.uint16(self.v).view(np.float16)
    
    def __repr__(self):
        return f"{np.uint16(self.v).view(np.float16)}"
    
    def __format__(self, spec):
        return format(np.uint16(self.v).view(np.float16), spec)

# Softfloat wrapper function signatures
lib.f16_add_wrapper.argtypes = [float16_t, float16_t]
lib.f16_add_wrapper.restype = float16_t
lib.f16_sub_wrapper.argtypes = [float16_t, float16_t]
lib.f16_sub_wrapper.restype = float16_t
lib.f16_mul_wrapper.argtypes = [float16_t, float16_t]
lib.f16_mul_wrapper.restype = float16_t
lib.f16_div_wrapper.argtypes = [float16_t, float16_t]
lib.f16_div_wrapper.restype = float16_t
lib.f16_sqrt_wrapper.argtypes = [float16_t]
lib.f16_sqrt_wrapper.restype = float16_t
