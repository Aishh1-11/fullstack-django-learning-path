
class Animal:

    clr: str
    leg_count : int
    name : str
    sound : str


    def set_name(self,name):

        self.name = name

    def walk(self):
        print("animal walks")

    def eat(self):
        print("animal eats")

    def sleep(self):
        print("animal sleeps")



dog_instance = Animal()

cat_instance = Animal()

dog_instance.walk()

cat_instance.eat()