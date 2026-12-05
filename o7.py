class product:
    def __init__(self,name,price,stock):
         self.name = name
         self.price = price
         self.stock = stock
class cart:
     def __init__(self):
         self.item = []
     def add__item(self,product):
          self.item.append(product)
     def remove__item(self,product):
         self.remove.item(product)
     def get__total(self):
        total=0
        for product in self.item:
            total = total+product.price
        return total
     def show_cart(self):
        for product in self.items:
            print(product.name, product.price)
        print("Total:", self.get_total())
p1 = product("Laptop", 50000, 5)
p2 = product("Mouse", 500, 10)
c1.cart()
c1.add_item(p1)
c1.add_item(p2)
c1.show_cart()
c1.remove_item(p2)
c1.show_cart()
