
class A:
    def show(self, num = 0):
        print("show in A ", num)

class B(A): 
    def show(self, num):
        print("show in B ", num + 4)
        super().show(num + 4)

class C(A):
    def show(self, num):
        print("show in C ", num + 2)
        super().show(num + 2)
class D(B, C):
    def show(self, num):
        print("show in D ", num)
        super().show(num)


d = D()

d.show(0)