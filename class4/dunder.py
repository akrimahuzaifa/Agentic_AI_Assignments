# dunder (Magic) methods __init__, __str__, __add__, __len__, __getitem__, __setitem__, __delitem__, __iter__, __next__, __contains__, __call__, __eq__, __ne__, __lt__, __le__, __gt__, __ge__


class Person:
    def __init__(self, name):
        self.name = name

    def __add__(self, myVar):
        new_name = f"{self.name} {myVar.name}"
        return Person(new_name)
        #return self.name + " " + myVar.name

    def __len__(self):
        return len(self.name)
        # count = 0
        # for char in self.name:
        #     count += 1
        # return count

    def __str__(self):
        return f"Welcome: {self.name}"

    def __repr__(self):
        return f"Developer view"
        #return f"Person({self.name})"

prs1 = Person("Usama")
prs2 = Person("Akrima")

# print(prs1)
# result = prs1 + prs2
# #print(result.name)
# print(result)


# print(len(prs2))
# print(prs1)



################


class ShoppingCart:
    def __init__(self, items):
        self.items = items

    def __str__(self):
        return f"Shopping cart items: {self.items}"

    def __add__(self, other):
        items = self.items + other.items
        return ShoppingCart(items)


cart1 = ShoppingCart(["soap", "shampoo"])
cart2 = ShoppingCart(["lotion", "mostiurizer"])

result = cart1 + cart2
print(result)