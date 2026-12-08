import  numpy as np
def matrix_dot_vector(a: list[list[int|float]], b: list[int|float]) -> list[int|float]:
    # Return a list where each element is the dot product of a row of 'a' with 'b'.
    # If the number of columns in 'a' does not match the length of 'b', return -1.
    result = -1
    a = np.array(a)
    b = np.array(b)
    #print(a.shape[0])
    #print(b.shape[0])
    if a.shape[1] == b.shape[0]:
        result = np.dot(a,b)
    return result
