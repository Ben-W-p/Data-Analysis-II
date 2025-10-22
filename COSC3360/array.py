#broadcasting
import numpy as np
x = np.array([[-0., -0.1, -0.2, -0.3],
              [0.4, 0.5, 0.6, 0.7],
              [0.8, 0.9, 1.0, 1.1]])
y = np.array([ 1, 2, 3, 4])
#broadcasting y to match x's shape, each row of x is multiplied by y
z = x * y
print(z)
a = x + y
print(a)