from dataclasses import dataclass

@dataclass
class Complex:
    a: float
    b: float

    def __add__(self, other):
        return Complex(self.a + other.a, self.b + other.b)

    def __sub__(self, other):
        return Complex(self.a - other.a, self.b - other.b)

    def __mul__(self, other):
        return Complex((self.a*other.a - self.b*other.b),
                       (self.a*other.b + self.b*other.a))

    def __truediv__(self, other):
        if other.a == 0 and other.b == 0:
            raise ZeroDivisionError
        else:
            return Complex((self.a*other.a + self.b*other.b)/(other.a**2 + other.b**2),
                           (self.b*other.a - self.a*other.b)/(other.a**2 + other.b**2))

    def magnitude(self):
        return (self.a**2 + self.b**2)**0.5

    def __str__(self):
        return f'{self.a} + {self.b}i'
    

if __name__ == '__main__':
    z1 = Complex(1, 2)
    z2 = Complex(a=3, b=4)

    print(z1 + z2)
    print(z1 - z2)
    print(z1 * z2)
    print(z1 / z2)
    print(f'{z1.magnitude():.2f}')
    print(f'{z2.magnitude():.2f}')

    '''
        Expected output is:
            4 + 6i
            -2 + -2i
            -5 + 10i
            0.44 + 0.08i
            2.24
            5.00
    '''