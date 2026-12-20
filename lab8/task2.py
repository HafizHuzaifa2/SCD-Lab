from abc import ABC, abstractmethod


class SparseMatrix(ABC):

    def __init__(self, rows, columns):
        self.rows = rows
        self.columns = columns

    
    def set(self, row, column, value):
        pass

    
    def get(self, row, column):
        pass

    
    def transpose(self):
        pass

    
    def add(self, other):
        pass

    
    def to_dense(self):
        pass

    
    def non_zero_count(self):
        pass


class newSparseMatrix(SparseMatrix):

    def __init__(self, rows, columns):
        super().__init__(rows, columns)

        self.data = {}

    def set(self, row, column, value):

        if row < 0 or row >= self.rows or column < 0 or column >= self.columns:
            raise IndexError("Index out of range")

        if value == 0:
            self.data.pop((row, column), None)
        else:
            self.data[(row, column)] = value

    def get(self, row, column):

        return self.data.get((row, column), 0)

    def transpose(self):

        result = newSparseMatrix(self.columns, self.rows)

        for (row, column), value in self.data.items():
            result.set(column, row, value)

        return result

    def add(self, other):

        if self.rows != other.rows or self.columns != other.columns:
            raise ValueError("Dimensions not matching")

        result = newSparseMatrix(self.rows, self.columns)

        for (row, column), value in self.data.items():
            result.set(row, column, value)

        for (row, column), value in other.data.items():
            result.set(row, column, result.get(row, column) + value)

        return result

    def to_dense(self):

        result = [[0 for j in range(self.columns)] for i in range(self.rows)]

        for (row, column), value in self.data.items():
            result[row][column] = value

        return result

    def non_zero_count(self):

        return len(self.data)

    def to_csr(self):

        values = []
        column_indices = []
        row_pointers = [0]

        for row in range(self.rows):

            for column in range(self.columns):

                value = self.get(row, column)

                if value != 0:
                    values.append(value)
                    column_indices.append(column)

            row_pointers.append(len(values))

        return values, column_indices, row_pointers

    def display(self):

        for row in self.to_dense():
            print(row)



m1 = newSparseMatrix(3, 3)

m1.set(0, 0, 5)
m1.set(0, 2, 8)
m1.set(1, 1, 6)
m1.set(2, 0, 9)

m2 = newSparseMatrix(3, 3)

m2.set(0, 1, 3)
m2.set(1, 1, 4)
m2.set(2, 2, 7)


print("First Sparse Matrix:")
m1.display()

print("\nSecond Sparse Matrix:")
m2.display()

print("\nAddition:")
m3 = m1.add(m2)
m3.display()

print("\nTranspose:")
m4 = m1.transpose()
m4.display()

print("\nNon Zero Count:")
print(m1.non_zero_count())

print("\nCOO Format:")
print(m1.data)

print("\nCSR Format:")
print(m1.to_csr())

print("\nDense Matrix:")
print(m1.to_dense())
