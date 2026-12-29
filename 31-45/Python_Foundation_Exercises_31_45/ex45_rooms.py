## Exercise 45 - Game Rooms

class DataRoom:

    def enter(self):
        print("\nWelcome to the Data Collection Room.")
        print("1. Collect training data")
        print("2. Skip data collection")

        choice = input("> ")

        if choice == "1":
            return "validation"
        elif choice == "2":
            return "failed"
        else:
            return "data"


class ValidationRoom:

    def enter(self):
        print("\nThe dataset contains missing values.")
        print("1. Clean the dataset")
        print("2. Ignore the missing values")

        choice = input("> ")

        if choice == "1":
            return "deployment"
        elif choice == "2":
            return "failed"
        else:
            return "validation"


class DeploymentRoom:

    def enter(self):
        print("\nThe AI model is ready for deployment.")
        print("1. Test and deploy the model")
        print("2. Deploy without testing")

        choice = input("> ")

        if choice == "1":
            return "finished"
        elif choice == "2":
            return "failed"
        else:
            return "deployment"