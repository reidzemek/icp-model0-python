#include "softfloat.h"

float16_t f16_add_wrapper(float16_t a, float16_t b) {
    return f16_add(a, b);
}

float16_t f16_sub_wrapper(float16_t a, float16_t b) {
    return f16_sub(a, b);
}

float16_t f16_mul_wrapper(float16_t a, float16_t b) {
    return f16_mul(a, b);
}

float16_t f16_div_wrapper(float16_t a, float16_t b) {
    return f16_div(a, b);
}

float16_t f16_sqrt_wrapper(float16_t a) {
    return f16_sqrt(a);
}
