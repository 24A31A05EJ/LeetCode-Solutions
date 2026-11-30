class Cashier:

    def __init__(self, n: int, discount: int, products: list[int], prices: list[int]):
        self.n = n
        self.discount = discount
        self.price_map = dict(zip(products, prices))
        self.count = 0

    def getBill(self, product: list[int], amount: list[int]) -> float:
        self.count += 1
        bill = sum(self.price_map[prod] * qty for prod, qty in zip(product, amount))

        if self.count % self.n == 0:
            bill = bill * ((100 - self.discount) / 100)

        return float(bill)