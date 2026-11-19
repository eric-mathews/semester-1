# Worksheet 1.5: Rectangle Class

class Rectangle:
    """
    A rectangle, with a width and a height.
    """
    def __init__(self, width, height):
        """
        Creates a Rectangle, given values for width and height.
        """
        if not isinstance(width, int) or not isinstance(height, int):
            raise TypeError
        if width<=0 or height<=0:
            raise ValueError
        # raising appropriate exceptions if necessary (see README.md)
        self.width = width
        self.height = height
    def is_square(self):
        """
        check if height=width
        """
        if self.height==self.width:
            return True
        else:
            return False
    def area(self):
        """
        height*width
        """
        return self.height*self.width
    def perimeter(self):
        """
        add length of all sides
        """
        return 2*(self.width+self.height)
# def main():
#     shape=Rectangle(12,12)
#     print(shape.area())
#     print(shape.is_square())
#     print(shape.perimeter())
# if __name__=="__main__":
#     main()

    # Implement methods is_square(), area() & perimeter() here
    # (See README.md for details of what they should do)
