class A:
    pass


class B(A):
    name = "ClassB"
    pass


class C(A):
    name = "Class C"
    pass


class X(B, C):
    pass

I, J = X.__bases__

instI = I()
instJ = J()
print(instI.name)
print(instJ.name)
print(isinstance(instI, I))
print(isinstance(instI, B))
