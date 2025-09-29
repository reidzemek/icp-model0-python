CC = gcc
CFLAGS = -O2 -fPIC
INCLUDES = -I ../berkeley-softfloat-3/source/include
LDFLAGS = -shared

SRC = softfloat_wrapper.c
SOFTFLOAT_DIR = ../berkeley-softfloat-3
SOFTFLOAT_BUILD = $(SOFTFLOAT_DIR)/build/Linux-x86_64-GCC
LIB = $(SOFTFLOAT_BUILD)/softfloat.a
TARGET = libsoftfloat_wrapper.so

all: $(TARGET)

$(TARGET): $(SRC) $(LIB)
	$(CC) $(CFLAGS) $(INCLUDES) $(LDFLAGS) $(SRC) $(LIB) -o $@

$(LIB):
	$(MAKE) -C $(SOFTFLOAT_BUILD)

clean:
	rm -f $(TARGET) *.o
	$(MAKE) -C $(SOFTFLOAT_BUILD) clean
