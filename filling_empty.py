import pandas as pd
import numpy as np
data = {
    'm1' : [5,0,3,0],
    'm2' : [0,4,0,2],
    'm3' : [3,0,0,5],
    'm4' : [0,2,4,0],
    'm5' : [4,0,0,3]
}
df = pd.DataFrame(data, index = ['u1','u2','u3','u4'])
print("\nOriginal Matrix:")
print(df)
df = df.replace(0, np.nan)
print("\nMatrix after replacing zeros:")
print(df)
movie_avg = df.mean(axis = 0)
print("\nMovie Averages:")
print(movie_avg)
filled_data = df.fillna(movie_avg)
print("\nFilling Matrix:")
print(filled_data)
cov_matrix = filled_data.cov()
print("\nMovie Covariance matrix:")
print(cov_matrix)