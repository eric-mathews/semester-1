# Worksheet 1.5: Person class

from datetime import date

class Person:
    """
    A Person, with a name and a date of birth.
    """
    def __init__(self,name,birth):
        """
        name str birth date
        """
        if not isinstance(name, str):
            raise TypeError
        if name=="":
            raise ValueError
        if not isinstance(birth,date):
            raise TypeError
        self.name=name
        self.birth=birth
    def initials(self):
        """
        first letter of each name
        """
        names=self.name.split()
        initial=""
        for name in names:
            initial=initial+name[0]
        return initial.upper()

    def is_birthday(self):
        """
        check if today is birthday
        """
        today=date.today()
        print(today)
        if self.birth.month==today.month and self.birth.day==today.day:
            return True
        else:
            return False
# def main():
#     Eric=Person("Eric Joshua Mathews",date(2008,6,13))
#     print(Eric.initials())
#     print(Eric.is_birthday())
# if __name__=="__main__":
#     main()
    # Write a constructor here to create and initialize name and
    # birth fields (see README.md for further details)

    # Implement methods initials() and is_birthday() here
    # (see README.md for further details)