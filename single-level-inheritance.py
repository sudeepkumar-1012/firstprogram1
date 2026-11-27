class A:
    def show(safe):
        print("this is fun A")
class B(A):
    pass
ref = B()
ref.show()