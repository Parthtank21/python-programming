class Order:
    def __init__(self, item, price):
        self.item = item
        self.price = price

    def __gt__(self, obj):
        return self.price > obj.price
    

o1 = Order("Smartphone", 25000)
o2 = Order("Laptop", 65000)

print(o1 > o2)
print(o2 > o1)
            
    

        