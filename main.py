# 7-m
class Animal:
    def __init__(self, type, sound):
        self.type = type
        self.sound = sound

    def make_sound(self):
        print(f"{self.type} {self.sound}")

a1 = Animal("cat", "miyov")

a1.make_sound()
