
class Super_hero:

    name: str
    universe: str

    def set_superhero(self,name,universe):

        self.name = name
        self.universe = universe

    def walk(self):

        print(self.name,"is walking")

    def run(self):

        print(self.name,"is running")


Super_hero_instance1 = Super_hero()
Super_hero_instance1.set_superhero("Iron Man","Marvel")
Super_hero_instance1.walk()

Super_hero_instance2 = Super_hero()
Super_hero_instance2.set_superhero("Batman","DC")
Super_hero_instance2.run()

Super_hero_instance3 = Super_hero()
Super_hero_instance3.set_superhero("Hulk","Marvel")
Super_hero_instance3.run()