# lista 1 zad 1

from zad_101 import Vector

vector_1 = Vector.from_list([1, 6, 1])
print(f"vector_1: {vector_1.values}")

vector_2 = Vector()
print(f"vector_2: {vector_2.values}\n")

print("Randomize vector_2:")
vector_2.random()
print(vector_2.values,"\n")

print(f"Size of vector_2: {vector_2.size}\n")

vector_sum = vector_1 + vector_2
print(f"Sum of vestor_1 and vector_2: {vector_sum}\n")

vector_difference = vector_1 - vector_sum
print(f"Difference of previous sum with vector_1: {vector_difference}\n")

print("Show __str__ effect:")
vector_3 = Vector.from_list([3, 432, 234, 42, 32])
print(f"vector_3: {vector_3}")

vector_4 = Vector.from_list([3, 33, 2, 2, 3])
print(f"vector_4: {vector_4}\n")

print(f"vector_1: {vector_1.values}")
print(f"vector_2: {vector_2.values}\n")

print("scalar product:")
print(f"vector_1 · vector_2 =  {vector_1.scalar_product(vector_2)}\n")

print("hadamard product:")
print(f"vector_1 * vector_2 =  {vector_1.hadamard_product(vector_2)}\n")


print(f"Vector length: {vector_2.length()}\n")


print(f"Sum of the elements: {vector_3.sum()}\n")


print(f"Scalar multiplication: {vector_1 * 8}\n")


print(f"Subset: {vector_4[3:5]}\n")


print("Check if `x` in set:")
print(f"3 in {vector_3} -> {3 in vector_3.values}")
print(f"0 in {vector_4} -> {0 in vector_4.values}")