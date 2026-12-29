## Exercise 45 - You Make a Game

from ex45_rooms import DataRoom, ValidationRoom, DeploymentRoom


class Game:

    def __init__(self):

        # Map room names to objects.
        self.rooms = {
            "data": DataRoom(),
            "validation": ValidationRoom(),
            "deployment": DeploymentRoom()
        }

    def play(self):

        current_room = "data"

        # Continue until the mission ends.
        while current_room not in ["finished", "failed"]:

            room = self.rooms[current_room]
            current_room = room.enter()

        if current_room == "finished":
            print("\nMission completed successfully!")
        else:
            print("\nMission failed. Try again.")


# Create and start the game.
game = Game()
game.play()