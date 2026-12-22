class Matrix:
    def __init__(self, rows: list[list[int]]) -> None:
        if rows and any(len(row) != len(rows[0]) for row in rows):
            raise ValueError('строки разной длины')
        self.rows = rows

    def shape(self) -> tuple[int, int]:
        if not self.rows:
            return (0, 0)
        return (len(self.rows), len(self.rows[0]))

    def transpose(self) -> 'Matrix':
        return Matrix([list(column) for column in zip(*self.rows)])

    def determinant(self) -> int:
        n = len(self.rows)
        if n == 1:
            return self.rows[0][0]
        if n == 2:
            return (self.rows[0][0] * self.rows[1][1]
                    - self.rows[0][1] * self.rows[1][0])
        if n == 3:
            r = self.rows
            return (r[0][0] * (r[1][1] * r[2][2] - r[1][2] * r[2][1])
                    - r[0][1] * (r[1][0] * r[2][2] - r[1][2] * r[2][0])
                    + r[0][2] * (r[1][0] * r[2][1] - r[1][1] * r[2][0]))
        raise NotImplementedError

    def __add__(self, other: 'Matrix') -> 'Matrix':
        if self.shape() != other.shape():
            raise ValueError('размеры не совпадают')
        return Matrix([
            [a + b for a, b in zip(row_a, row_b)]
            for row_a, row_b in zip(self.rows, other.rows)
        ])

    def __matmul__(self, other: 'Matrix') -> 'Matrix':
        m, n = self.shape()
        n2, k = other.shape()
        if n != n2:
            raise ValueError('число столбцов A != число строк B')
        columns_b = list(zip(*other.rows))
        return Matrix([
            [sum(a * b for a, b in zip(row, column)) for column in columns_b]
            for row in self.rows
        ])

    @classmethod
    def identity(cls, n: int) -> 'Matrix':
        return cls([
            [1 if i == j else 0 for j in range(n)]
            for i in range(n)
        ])


class SquareMatrix(Matrix):
    def __init__(self, rows: list[list[int]]) -> None:
        super().__init__(rows)
        m, n = self.shape()
        if m != n:
            raise ValueError('матрица не квадратная')

    def power(self, exp: int) -> 'SquareMatrix':
        if exp < 0:
            raise ValueError('степень должна быть неотрицательной')
        result = Matrix.identity(len(self.rows))
        for _ in range(exp):
            # именно оператор @, чтобы подчиняться __matmul__ из Matrix
            result = result @ self
        return result
