#clousre - A closure is a function that remembers and access variable from its enclosing (outer) function  even after the out function has finished executing 
def outer():
    message = "hello student"
    def inner():
        print(message)
    return inner
result = outer()
print(result)


def bank_Account(balnace):
    def deposit(amount):
        nonlocal balnace
        balance += amount
        print("current Balnce:",balance)
    return deposit
account = bank_Account(200)
account(200)

