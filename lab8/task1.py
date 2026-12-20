
from abc import ABC, abstractmethod

class Matrix(ABC):

    def __init__(self, rows, columns, fill_value=0):
        pass

    def get(self, row, column):
        pass

    def set(self, row, column, value):
        pass

    def add(self, other):
        pass

    def multiply(self, other):
        pass

    def transpose(self):
        pass

    def display(self):
        pass


class newMatrix(Matrix):

    def __init__(self, rows, columns, fill_value=0):
        self.rows = rows
        self.columns = columns
        self.val = [[fill_value for j in range(columns)] for i in range(rows)]

    def get(self, row, column):
        return self.val[row][column]

    def set(self, row, column, value):
        self.val[row][column] = value

    def add(self, other):
        if self.rows != other.rows or self.columns != other.columns:
            raise ValueError("Dimension not found")

        result = newMatrix(self.rows, self.columns)

        for i in range(self.rows):
            for j in range(self.columns):
                result.val[i][j] = self.val[i][j] + other.val[i][j]

        return result

    def multiply(self, other):
        if self.columns != other.rows:
            raise ValueError("Dimension not found")

        result = newMatrix(self.rows, other.columns)

        for i in range(self.rows):
            for j in range(other.columns):
                for k in range(self.columns):
                    result.val[i][j] += self.val[i][k] * other.val[k][j]

        return result

    def transpose(self):
        result = newMatrix(self.columns, self.rows)

        for i in range(self.rows):
            for j in range(self.columns):
                result.val[j][i] = self.val[i][j]

        return result

    def display(self):
        for row in self.val:
            print(row)


m1 = newMatrix(2, 2)

m1.set(0, 0, 1)
m1.set(0, 1, 2)
m1.set(1, 0, 3)
m1.set(1, 1, 4)


m2 = newMatrix(2, 2)

m2.set(0, 0, 5)
m2.set(0, 1, 6)
m2.set(1, 0, 7)
m2.set(1, 1, 8)

print("First Matrix:")
m1.display()

print("\nSecond Matrix:")
m2.display()

print("\nAddition:")
m3 = m1.add(m2)
m3.display()

print("\nMultiplication:")
m4 = m1.multiply(m2)
m4.display()

print("\nTranspose:")
m5 = m1.transpose()
m5.display()

print("\nGet Element:")
print(m1.get(0, 1))
