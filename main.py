def f(x):
    return (2*x)/(4*x**2 + 16) + 2.18**x - x

inputs_by_the_user = []

while True:
        value = input ("Enter a number, if you finished, type 'END': ")
        if value == "END":
            break
        else:
            number = float(value)
            inputs_by_the_user.append(number)

outputs_from_function = []

for x in inputs_by_the_user:
    outputs_from_function.append(f(x))

print("Inputs:", inputs_by_the_user)
print("Outputs:", outputs_from_function)