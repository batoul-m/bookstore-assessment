class Book:
    def __init__(self, title: str, price: float):
        self.title = title
        self.price = float(price)
    
    def __str__(self) -> str:
        return f"{self.title} - ${self.price:.2f}"
    
    def __gt__(self, other: "Book") -> bool:
        if not isinstance(other, Book):
            return NotImplemented
        return self.price > other.price