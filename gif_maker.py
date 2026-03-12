import imageio.v3 as iio

filenames = ["day06.png", "day09.png", "day12.png"]

images = []

for filename in filenames:
    images.append(iio.imread(filename))

iio.imwrite("distribution.gif", images, duration = 500, loop = 0)
