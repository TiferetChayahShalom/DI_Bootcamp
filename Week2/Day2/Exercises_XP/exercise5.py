from matplotlib.pylab import size


def make_shirt(size="large", text="I love Python"):
    print(f"The size of the shirt is {size} and the text is {text}.")

# Default values
make_shirt()

# Medium shirt with default message
make_shirt(size="medium")

# Custom message
make_shirt(size="small", text="Custom message")

# Bonus: Keyword arguments
make_shirt(text="Hello!", size="small")