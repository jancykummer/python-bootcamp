class Person:
    def __init__(self, first_name, last_name):
        # TODO: Store first_name and last_name on the object
        self.first_name = first_name
        self.last_name = last_name
        pass

    def introduce(self):
        # TODO: Return "I'm <first name> <last name>!"
        return f"I'm {self.first_name} {self.last_name}!"

        pass

person = Person("Juan", "Santos")
print(person.introduce())
