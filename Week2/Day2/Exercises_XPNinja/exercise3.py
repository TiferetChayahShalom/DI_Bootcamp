from turtle import down


def box_printer(*args):
    max_length = max(len(word) for word in args)

    print("*" * (max_length + 4))

    for word in args:
        print("* " + word.ljust(max_length) + " *")

    print("*" * (max_length + 4))



box_printer("Hello", "World", "in", "reallylongword", "a", "frame")
