import sys
import os
import struct
import math

# input function with validation of input data
def input_x():
    x = float(input("Enter data(radians): "))
    if x == 0:
        raise ZeroDivisionError("X can not be 0 ")
    elif x % (math.pi*2) == 0:
        raise ZeroDivisionError("X can not be divided by 2*pi")
    return x

def write_text_file (filename: str, result: float):
    with open(filename, 'w') as f:
        f.write(str(result))

def write_binary_file (filename: str, result: float):
    with open(filename, 'wb') as f:
        f.write(struct.pack('f', result))

def read_txt_file (filename: str):
    if os.path.exists(filename):
        with open(filename, "r") as f:
            return float(f.read())
    raise FileNotFoundError(f"File {filename} not found.")

def read_binary_file (filename: str):
    if os.path.exists(filename):
        with open(filename, "rb") as f:
            return struct.unpack('f', f.read())
    raise FileNotFoundError(f"File {filename} not found.")

if __name__ == "__main__":
    try:
        x = input_x()
        res = 1/math.tan(x)
        write_text_file("text.txt", res)
        write_binary_file("binary.bin", res)
        print("Result is: {0}".format(read_txt_file("text.txt")))
        print("Result is: {0}".format(read_binary_file("binary.bin")))

    except Exception as e:
        print(e)
        sys.exit(-1)
    
