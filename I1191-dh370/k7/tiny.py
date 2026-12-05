import numpy as np
x = np.arange(1.0, 9.0)
y = np.exp(x / 4)
c = np.polyfit(x, y, 3)
print(c[0])
