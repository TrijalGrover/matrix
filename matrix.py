class matrix:
    def __init__(self, size, values = None):
        split = (size.replace(" ", "")).split("x")
        self.i = int(split[0])
        self.j = int(split[1])
        
        if self.i <= 0 or self.j <= 0:
            print("Matrix dimensions must be positive integers!")
            exit()
        
        if not values:
            values = dict()
        self.matrix = values
            
        if not values:
            for i in range(1, self.i + 1):
                for j in range(1, self.j + 1):
                    entry = input("Enter matrix value for position ({}, {}): ".format(i, j))
                    
                    try:
                        entry = float(entry)
                    except ValueError:
                        print("Invalid datatype entered, please restart the program!")
                        exit()
                    
                    if entry.is_integer():
                        entry = int(entry)
                        
                    x = entry
                    self.matrix[(i, j)] = x
        
    def __str__(self):
        row = "| "
        for i in range(1, self.i + 1):
            for j in range(1, self.j + 1):
                row = row + str(self.matrix.get((i, j))) + " "
                
            if (i, j) == (self.i, self.j):
                row = row + "|"
            else:
                row = row + "|" + "\n| "
        return row
    
    def __add__(self, other):
        if not isinstance(other, matrix):
            print("Invalid datatype, please restart the program!")
            return
        if (self.i, self.j) != (other.i, other.j):
            print("Matrix addition is only possible on matrices of the same size!")
            return
        else:
            values = dict()
            for i in range(1, self.i + 1):
                for j in range(1, self.j + 1):
                    x = self.matrix.get((i, j)) + other.matrix.get((i, j))
                    
                    if int(x) == x:
                        x = int(x)
                    values[(i, j)] = x
            return matrix("{}x{}".format(self.i, self.j), values)
        
    def __sub__(self, other):
        if not isinstance(other, matrix):
            print("Invalid datatype, please restart the program!")
            return
        if (self.i, self.j) != (other.i, other.j):
            print("Matrix subtraction is only possible on matrices of the same size!")
            return
        else:
            sub = other * -1
            return self + sub
    
    def __mul__(self, other):
        if type(other) in (float, int):
            values = dict()
            for i in range(1, self.i + 1):
                for j in range(1, self.j + 1):
                    x = self.matrix.get((i, j)) * other
    
                    if int(x) == x:
                        x = int(x)
                    values[(i, j)] = x
            return matrix("{}x{}".format(self.i, self.j), values)
        elif isinstance(other, matrix):
            if self.j != other.i:
                print("Matrix multiplication is not possible on these matrices!")
                return
            else:
                values = {}
                
                for i in range(1, self.i + 1):
                    for j in range(1, other.j + 1):
                        value = 0   
                        for k in range(1, self.j + 1):
                            value += (self.matrix.get((i, k)) * other.matrix.get((k, j)))
                            
                        if int(value) == value:
                            value = int(value)
                        values[(i, j)] = value
                return matrix("{}x{}".format(self.i, other.j), values)
        else:
            print("Invalid datatype, please restart the program!")
    
    def __rmul__(self, other):
        return self * other
    
    def __eq__(self, other):
        if not isinstance(other, matrix):
            return False
        else:            
            if (self.i, self.j) != (other.i, other.j):
                return False
            
            for i in range(1, self.i + 1):
                for j in range(1, self.j + 1):
                    if self.matrix.get((i, j)) != other.matrix.get((i, j)):
                        return False
            return True
    
    def __lt__(self, other):
        print("Invalid operation!")
        return
    def __le__(self, other):
        print("Invalid operation!")
        return
    
    def __gt__(self, other):
        print("Invalid operation!")
        return
    def __ge__(self, other):
        print("Invalid operation!")
        return
    
    def __ne__(self, other):
        return not self == other
    
    def det(self):
        if self.i != self.j:
            print("The determinant can only be determined for square matrices!")
            return
        else:
            if (self.i, self.j) == (1, 1):
                return self.matrix[(1,1)]
            elif (self.i, self.j) == (2, 2):
                matrix = self.matrix
                return matrix[(1, 1)] * matrix[(2, 2)] - ( matrix[(1, 2)] * matrix[(2, 1)] )
            elif (self.i, self.j) == (3, 3):
                matrix = self.matrix
                return matrix[(1, 1)] * ( matrix[(2, 2)] * matrix[(3, 3)] - ( matrix[(2, 3)] * matrix[(3, 2)] )) - matrix[(1, 2)] * ( matrix[(2, 1)] * matrix[(3, 3)] - ( matrix[(2, 3)] * matrix[(3, 1)] )) + matrix[(1, 3)] * ( matrix[(2, 1)] * matrix[(3, 2)] - ( matrix[(2, 2)] * matrix[(3, 1)] ))
            else:
                print("Determinant operations aren't supported for matrices with dimensions larger than (3 x 3)!")
                return