import matplotlib.pyplot as p

# First let us put some time series data into a variable (list)

values = [3, 8, 1, 10, 5, 2, 7, 11, 20, 7, 1, 1, 5, 2]
# Because it is a timeseries the data MUST BE IN ORDER
# From earliest to latest

# Make the plot
p.plot(values, marker="o") # Add a marker dot

# Show the plot
p.show()
