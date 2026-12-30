import math
from turtle import down

class Pagination:
    def __init__(self, items=None, page_size=10):
        self.items = items if items is not None else []
        self.page_size = page_size
        self.current_idx = 0

        if page_size <= 0:
            raise ValueError("Page size must be positive.")

        self.total_pages = math.ceil(len(self.items) / self.page_size)

    # Get items visible on the current page
    def get_visible_items(self):
        start = self.current_idx * self.page_size
        end = start + self.page_size

        return self.items[start:end]

    # Go to a specific page (1-based indexing)
    def go_to_page(self, page_num):
        if not isinstance(page_num, int) or not 1 <= page_num <= self.total_pages:
            raise ValueError("Page number is out of range.")

        self.current_idx = page_num - 1
        return self

    # Go to the first page
    def first_page(self):
        self.current_idx = 0
        return self

    # Go to the last page
    def last_page(self):
        if self.total_pages > 0:
            self.current_idx = self.total_pages - 1
        return self

    # Go to the next page
    def next_page(self):
        if self.current_idx < self.total_pages - 1:
            self.current_idx += 1
        return self

    # Go to the previous page
    def previous_page(self):
        if self.current_idx > 0:
            self.current_idx -= 1
        return self

    # Display current page items as a string
    def __str__(self):
        return "\n".join(str(item) for item in self.get_visible_items())



# =====================================
# TEST THE PAGINATION CLASS
# =====================================

alphabetList = list("abcdefghijklmnopqrstuvwxyz")

p = Pagination(alphabetList, 4)

# Test visible items
print(p.get_visible_items())

# Test next page
p.next_page()
print(p.get_visible_items())

# Test last page
p.last_page()
print(p.get_visible_items())

# Test string representation
print("\nCurrent page:")
print(str(p))

# Test invalid page numbers
try:
    p.go_to_page(10)
except ValueError as error:
    print(error)

try:
    p.go_to_page(0)
except ValueError as error:
    print(error)

# Test method chaining
p.first_page().next_page().next_page().next_page()

print("\nMethod chaining:")
print(p.get_visible_items())