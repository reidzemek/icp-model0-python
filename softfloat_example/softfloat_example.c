#include <stdio.h>
#include <stdint.h>
#include <string.h>     // for memcpy()
#include <math.h>       // for sqrt()
#include "softfloat.h"

int main() {
    double a = 15.0001;
    double b = 13.32;  // small value to expose precision loss

    // Wrap native doubles as SoftFloat float64_t using memcpy
    float64_t a64, b64;
    memcpy(&a64.v, &a, sizeof(a64.v));
    memcpy(&b64.v, &b, sizeof(b64.v));

    // Convert to lower precision SoftFloat types
    float16_t a16 = f64_to_f16(a64);
    float16_t b16 = f64_to_f16(b64);

    // Convert the 16-bit inputs to double precision for printing
    double d_a16, d_b16;
    float64_t a16_64 = f16_to_f64(a16);
    float64_t b16_64 = f16_to_f64(b16);
    memcpy(&d_a16, &a16_64.v, sizeof(d_a16));
    memcpy(&d_b16, &b16_64.v, sizeof(d_b16));

    // Perform each mathematical operation from the softfloat library
    float16_t sum16 = f16_add(a16, b16);
    float16_t diff16 = f16_sub(a16, b16);
    float16_t prod16 = f16_mul(a16, b16);
    float16_t quot16 = f16_div(a16, b16);
    float16_t neg16 = f16_sub(i32_to_f16(0), a16);
    float16_t sqrt16 = f16_sqrt(a16);

    // Convert back to double precision for printing
    double d_sum16, d_diff16, d_prod16, d_quot16, d_neg16, d_sqrt16;
    float64_t sum16_64 = f16_to_f64(sum16);
    float64_t diff16_64 = f16_to_f64(diff16);
    float64_t prod16_64 = f16_to_f64(prod16);
    float64_t quot16_64 = f16_to_f64(quot16);
    float64_t neg16_64 = f16_to_f64(neg16);
    float64_t sqrt16_64 = f16_to_f64(sqrt16);
    memcpy(&d_sum16, &sum16_64.v, sizeof(d_sum16));
    memcpy(&d_diff16, &diff16_64.v, sizeof(d_diff16));
    memcpy(&d_prod16, &prod16_64.v, sizeof(d_prod16));
    memcpy(&d_quot16, &quot16_64.v, sizeof(d_quot16));
    memcpy(&d_neg16, &neg16_64.v, sizeof(d_neg16));
    memcpy(&d_sqrt16, &sqrt16_64.v, sizeof(d_sqrt16));

    printf("\n--- C double precision arithmetic VS 16-bit floating point arithmetic " 
           "using Berkeley SoftFloat ---\n\n");

    printf("a   = %0.17f, b   = %0.17f\n", a, b);
	printf("a16 = %0.17f, b16 = %0.17f\n\n", d_a16, d_b16);

    printf("--- ADDITION ---\n");
	printf("a + b     = %0.17f\n", a+b);
    printf("a16 + b16 = %0.17f\n\n", d_sum16);

    printf("--- SUBTRACTION ---\n");
	printf("a - b     = %0.17f\n", a-b);
    printf("a16 - b16 = %0.17f\n\n", d_diff16);

    printf("--- MULTIPLICATION ---\n");
	printf("a * b     = %0.17f\n", a*b);
    printf("a16 * b16 = %0.17f\n\n", d_prod16);

    printf("--- DIVISION ---\n");
	printf("a / b     = %0.17f\n", a/b);
    printf("a16 / b16 = %0.17f\n\n", d_quot16);

    printf("--- Negation ---\n");
	printf("- a       = %0.17f\n", - a);
    printf("- a16     = %0.17f\n\n", d_neg16);

    printf("--- SQUARE ROOT ---\n");
	printf("sqrt(a)   = %0.17f\n", sqrt(a));
    printf("sqrt(a16) = %0.17f\n\n", d_sqrt16);

    return 0;
}
