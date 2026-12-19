numbers = [1, 2, 3, 4]
doubled = [n * 2 for n in numbers]
print(doubled)

totals = [1250.00, 980.50, 40.00]
with_tax = [t * 1.075 for t in totals]
print(with_tax)

big = [t for t in totals if t > 500]
print(big)
