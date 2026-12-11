# p06_multiple_mro_run.py

class A:
    def show(self):
        print("A")

class B:
    def show(self):
        print("B")

class C:
    def show(self):
        print("C")

class D(B,C):
    pass

def main():
    d = D()

    d.show()

    print([ cls.__name__ for cls in D.mro()])


if __name__ == "__main__":
    main()