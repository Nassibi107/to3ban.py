

# print the different types of numbers in on e line using any formatting method
intNum = 10
FloatNum = 10.5
ComplexNum = 5 + 3j

print("Integer: {:d}\nFloat:{:.1f}\nComplex: {}".format(intNum, FloatNum, ComplexNum))

#Print the imaginary part of the complex number "1+2j" on the first line, 
# and print the real part on the second line.

complexNum = 1 + 2j
print("Imaginary part: {}".format(complexNum.imag))
print("Real part: {}".format(complexNum.real))

#Convert the number 10 to a floating-point number with ten digits after the decimal point.

num = 10
num_float = float(num)
print("Floating-point number with ten digits after the decimal point: {:.10f}".format(num_float))

# Convert the number 159.650 to an integer and print it on the first line; then, on the second line, print its type to verify that it is an integer.
num = 159.650
num_int = int(num)
print(f"orinal number: {num}")
print(f"Integer: {num_int}")
print("Type: {}".format(type(num_int)))

# Place the appropriate mathematical operator in place of the question mark to make the result correct in the following examples.
# 100 ? 115 = -15
# 50 ? 30 = 1500
# 21 ? 4 = 1
# 110 ? 11 = 10
# 97 ? 20 = 4

print("100 - 155 = {}".format(100 - 115));
print("50 * 30 = {}".format(50 * 30));  
print("21 // 4 = {}".format(21 // 4));
print("110 / 11 = {}".format(110 / 11));
print("97 % 20 = {}".format(97 % 20));

