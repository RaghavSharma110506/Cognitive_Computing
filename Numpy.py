import numpy as np
from PIL import Image

# Q1(a)
arr = np.array([1, 2, 3, 6, 4, 5])
print(arr[::-1])

# Q1(b)
array1 = np.array([[1, 2, 3], [2, 4, 5], [1, 2, 3]])
print(array1.flatten())
print(np.ravel(array1))

# Q1(c)
arr1 = np.array([[1, 2], [3, 4]])
arr2 = np.array([[1, 2], [3, 4]])
print(np.array_equal(arr1, arr2))
print(arr1 == arr2)

# Q1(d)(i)
x = np.array([1, 2, 3, 4, 5, 1, 2, 1, 1, 1])
values, counts = np.unique(x, return_counts=True)
max_count = counts.max()
most_frequent = values[counts == max_count]
print(most_frequent)
print(np.where(np.isin(x, most_frequent))[0])

# Q1(d)(ii)
y = np.array([1, 1, 1, 2, 3, 4, 2, 4, 3, 3])
values, counts = np.unique(y, return_counts=True)
max_count = counts.max()
most_frequent = values[counts == max_count]
print(most_frequent)
print(np.where(np.isin(y, most_frequent))[0])

# Q1(e)
gfg = np.matrix('[4, 1, 9; 12, 3, 1; 4, 5, 6]')
print(np.sum(gfg))
print(np.sum(gfg, axis=1))
print(np.sum(gfg, axis=0))

# Q1(f)
n_array = np.array([[55, 25, 15], [30, 44, 2], [11, 45, 77]])
print(np.trace(n_array))

eigen_values, eigen_vectors = np.linalg.eig(n_array)
print(eigen_values)
print(eigen_vectors)

print(np.linalg.inv(n_array))
print(np.linalg.det(n_array))

# Q1(g)(i)
p = np.array([[1, 2], [2, 3]])
q = np.array([[4, 5], [6, 7]])
print(np.matmul(p, q))
print(np.cov(p.flatten(), q.flatten()))

# Q1(g)(ii)
p = np.array([[1, 2], [2, 3], [4, 5]])
q = np.array([[4, 5, 1], [6, 7, 2]])
print(np.matmul(p, q))
print(np.cov(p.flatten(), q.flatten()))

# Q1(h)
x = np.array([[2, 3, 4], [3, 2, 9]])
y = np.array([[1, 5, 0], [5, 10, 3]])

print(np.inner(x, y))
print(np.outer(x, y))

cartesian_product = np.array(np.meshgrid(x.flatten(), y.flatten())).T.reshape(-1, 2)
print(cartesian_product)

# Q2(a)
array = np.array([[1, -2, 3], [-4, 5, -6]])

print(np.abs(array))

print(np.percentile(array, [25, 50, 75]))
print(np.percentile(array, [25, 50, 75], axis=0))
print(np.percentile(array, [25, 50, 75], axis=1))

print(np.mean(array))
print(np.mean(array, axis=0))
print(np.mean(array, axis=1))

print(np.median(array))
print(np.median(array, axis=0))
print(np.median(array, axis=1))

print(np.std(array))
print(np.std(array, axis=0))
print(np.std(array, axis=1))

# Q2(b)
a = np.array([-1.8, -1.6, -0.5, 0.5, 1.6, 1.8, 3.0])

print(np.floor(a))
print(np.ceil(a))
print(np.trunc(a))
print(np.round(a))

# Q3(a)
array = np.array([10, 52, 62, 16, 16, 54, 453])

print(np.sort(array))
print(np.argsort(array))
print(np.sort(array)[:4])
print(np.sort(array)[-5:])

# Q3(b)
array = np.array([1.0, 1.2, 2.2, 2.0, 3.0, 2.0])

print(array[array == array.astype(int)])
print(array[array != array.astype(int)])

# Q4(a)
def img_to_array(path):
    image = Image.open(path)

    if image.mode == "RGB":
        image_array = np.array(image)
        np.savetxt("image_rgb.txt", image_array.reshape(-1, 3), fmt="%d")

    elif image.mode == "L":
        image_array = np.array(image)
        np.savetxt("image_grayscale.txt", image_array, fmt="%d")

    else:
        image = image.convert("RGB")
        image_array = np.array(image)
        np.savetxt("image_rgb.txt", image_array.reshape(-1, 3), fmt="%d")

# Q4(b)
rgb_data = np.loadtxt("image_rgb.txt")
print(rgb_data)

gray_data = np.loadtxt("image_grayscale.txt")
print(gray_data)