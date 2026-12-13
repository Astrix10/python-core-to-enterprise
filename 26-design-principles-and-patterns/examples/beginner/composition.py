"""Beginner: compose behavior from collaborators."""
class Engine:
    def start(self) -> str:
        return "engine started"

class Car:
    def __init__(self, engine: Engine) -> None:
        self.engine = engine

    def start(self) -> str:
        return self.engine.start()

if __name__ == "__main__":
    print(Car(Engine()).start())
