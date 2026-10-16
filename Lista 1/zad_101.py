# lista 1 zad 1

from random import uniform
from math import sqrt

class Vector():
    def __init__(self, size=3):
        """Konstruktor zwracający wektor zerowy o danym rozmiarze(size)"""
        self.size = size
        self.values = [0]*size

    @classmethod
    def from_list(cls, iterable):
        """Metoda do wczytywania elementów wektora z listy podanej jako argument(iterable) - tworzy nowy obiekt"""
        new_vector = cls()
        new_vector.values = iterable
        return new_vector

    def overwrite(self, iterable):
        """Metoda do wczytywania elementów wektora z listy podanej jako argument(iterable) - nadpisuje stworzony obiekt"""
        self.values = iterable 
        return self

    def random(self):
        """Metoda do losowej generacji elementów wektora """
        self.values = [uniform(0,1) for _ in range (self.size)]
        return self

    def length(self):
        """Metoda wyliczającą długość wektora"""
        total = 0
        for index in range (self.size):
            total += (self[index])**2
        distance = sqrt(total)
        return distance

    def sum(self):
        """Metoda wyliczającą sumę elementów wektora"""
        return sum(self)

    def scalar_product(self, other):
        """Metoda wyliczającą iloczyn skalarny dwóch wektorów"""
        if (self.size != other.size):
            return ValueError
        else:
            new_vector = Vector()
            new_vector.values = [self[i]*other[i] for i in range (self.size)]
            scalar = new_vector.sum()
            return scalar

    def hadamard_product(self, other):
        """Mnożenie i-tych elementów wektorów ze sobą"""
        if (self.size != other.size):
            return ValueError
        else:
            new_vector = Vector()
            new_vector.values = [self[i]*other[i] for i in range (self.size)]
            return new_vector

    def __mul__(self, scalar):
        """Mnożenie wektora przez skalar(scalar)"""
        return [values*scalar for values in self]

    def __add__(self, other):
        """Operator dodawania dwóch wektorów"""
        if (self.size != other.size):
            return ValueError
        else:
            new_vector = Vector()
            new_vector.values = [self[i]+other[i] for i in range (self.size)]
            return new_vector

    def __sub__(self, other):
        """Operator odejmowania dwóch wektorów"""
        if (self.size != other.size):
            return ValueError
        else:
            new_vector = Vector()
            new_vector = [self[i]-other[i] for i in range (self.size)]
            return new_vector

    def __getitem__(self, index):
        """Operator [] pozwalający na dostęp do konkretnych elementów wektora"""
        return self.values[index]

    def __contains__(self, value):
        """Operator in sprawdzający przynależność elementu do wektora."""
        return self.values.count(value) > 0

    def __str__(self):
        """Reprezentacja tekstowa wektora zwracająca wektor w postaci: [elementy oddzielone przecinkiem]"""
        return f"{self.values}"

    def __repr__(self):
        """Reprezentacja tekstowa wektora zwracająca wektor w postaci: [elementy oddzielone przecinkiem]"""
        return self.values