import numpy as np

def calculate(list):

    if len(list) != 9:
        raise ValueError("List must contain nine numbers.")

    matrix = np.array(list).reshape(3, 3)

    calculations = {}
    operations = {
        'mean': np.mean,
        'variance': np.var,
        'standard deviation': np.std,
        'max': np.max,
        'min': np.min,
        'sum': np.sum
    }

    for op_name, op_func in operations.items():
      axis0_val = op_func(matrix, axis=0).tolist()
      axis1_val = op_func(matrix, axis=1).tolist()
      flattened_val = op_func(matrix).tolist()

      calculations[op_name] = [axis0_val, axis1_val, flattened_val]

    return calculations