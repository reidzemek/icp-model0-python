# Makefile for building test program with Berkeley SoftFloat

# Compiler
CC = gcc

# SoftFloat paths
SOFTFLOAT_DIR = ../berkeley-softfloat-3
SOFTFLOAT_BUILD = $(SOFTFLOAT_DIR)/build/Linux-x86_64-GCC
SOFTFLOAT_LIB = $(SOFTFLOAT_BUILD)/softfloat.a
INCLUDES = -I$(SOFTFLOAT_DIR)/source/include

# Source file
SRC = softfloat_example.c

# Output executable
OUT = softfloat_example

# Compiler flags (optional: add -Wall -O2)
CFLAGS = -Wall -O2

# Default target
all: $(OUT)

# Build the test program
$(OUT): $(SRC) $(SOFTFLOAT_LIB)
	$(CC) $(CFLAGS) $(INCLUDES) $(SRC) $(SOFTFLOAT_LIB) -o $(OUT)

# Build SoftFloat first if needed
$(SOFTFLOAT_LIB):
	$(MAKE) -C $(SOFTFLOAT_BUILD) softfloat.a

# Clean rule
clean:
	rm -f $(OUT)
	$(MAKE) -C $(SOFTFLOAT_BUILD) clean
