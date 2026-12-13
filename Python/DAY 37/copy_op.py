
import copy

original = {
    "name": "Rahul",
    "marks": [80, 90, 95]
}

shallow = copy.copy(original)

deep = copy.deepcopy(original)

shallow["marks"][0] = 50
deep["marks"][1] = 40

print("Original:", original)
print("Shallow:", shallow)
print("Deep:", deep)


# OUTPUT:

# Original: {'name': 'Rahul', 'marks': [50, 90, 95]}
# Shallow: {'name': 'Rahul', 'marks': [50, 90, 95]}
# Deep: {'name': 'Rahul', 'marks': [80, 40, 95]}