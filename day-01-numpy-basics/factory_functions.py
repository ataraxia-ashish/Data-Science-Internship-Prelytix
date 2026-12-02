import numpy as np

# 3x4 array of 0.0
np.zeros((3, 4)) 

# 2x3 array of 1.0
np.ones((2, 3)) 

 # 2x2 array of 7
np.full((2, 2), 7)

# 3x3 identity matrix
np.eye(3) 

 # Untilization
np.empty((2, 2))


# Range functions

# [0 1 2 ... 9]
np.arange(10) 

 # [0 3 6 9 12 15 18]
np.arange(0, 20, 3)

# [0. 0.25 0.5 0.75 1.]
np.linspace(0, 1, 5) 

 # [1. 10. 100.]
np.logspace(0, 2, 3)


# Random arrays

# uniform [0,1)
np.random.rand(3, 3) 

# standard normal
np.random.randn(3, 3) 

# 3x3 array of random integers from    1 to 9
np.random.randint(1, 10, size=(3, 3))
