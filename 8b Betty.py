# Import necessary libraries
# tkinter is used for creating the graphical user interface (GUI)
# random is used to generate a random waiting time
# time is used to measure the elapsed time
import tkinter as tk
import random
import time

# --- Main Application Class ---
# We use a class to group all the game's functions and variables together.
# This is a good practice for organizing code.
class WaitingGame:
    def __init__(self, master):
        """
        This is the constructor method. It runs when we first create the game.
        It sets up the main window and all the widgets (labels, buttons).
        'master' is the main window of our application.
        """
        self.master = master
        master.title("The Waiting Game") # Set the window title
        master.geometry("400x250") # Set the size of the window (width x height)

        # --- Game State Variables ---
        # These variables will store information while the game is running.
        self.start_time = 0
        self.target_time = 0

        # --- Create Widgets ---
        # Create a label to show instructions to the player.
        self.instructions_label = tk.Label(master, text="I will give you a time to wait.\nClick 'Start' and then click 'Stop' after that time!", font=("Arial", 12))
        self.instructions_label.pack(pady=10) # .pack() places the widget in the window

        # Create a label to display the target waiting time.
        self.time_label = tk.Label(master, text="", font=("Arial", 14, "bold"))
        self.time_label.pack(pady=10)

        # Create a 'Start' button that calls the self.start_game method when clicked.
        self.start_button = tk.Button(master, text="Start", command=self.start_game, font=("Arial", 12), width=15)
        self.start_button.pack(pady=5)

        # Create a 'Stop' button that calls the self.stop_game method when clicked.
        # It is initially disabled until the game starts.
        self.stop_button = tk.Button(master, text="Stop", command=self.stop_game, font=("Arial", 12), width=15, state=tk.DISABLED)
        self.stop_button.pack(pady=5)

        # Create a label to show the result of the player's attempt.
        self.result_label = tk.Label(master, text="", font=("Arial", 12, "italic"))
        self.result_label.pack(pady=10)

    def start_game(self):
        """
        This method is called when the 'Start' button is clicked.
        It prepares a new round of the game.
        """
        # Generate a random integer between 3 and 8 seconds for the waiting time.
        self.target_time = random.randint(3, 8)

        # Update the label to show the target time to the player.
        self.time_label.config(text=f"Please wait for {self.target_time} seconds...")

        # Record the exact time when the game starts.
        self.start_time = time.time()

        # Clear the result from the previous round.
        self.result_label.config(text="")

        # Disable the 'Start' button so you can't click it again during a round.
        self.start_button.config(state=tk.DISABLED)
        # Enable the 'Stop' button so the player can end the round.
        self.stop_button.config(state=tk.NORMAL)

    def stop_game(self):
        """
        This method is called when the 'Stop' button is clicked.
        It calculates the result and displays feedback.
        """
        # Record the exact time when the 'Stop' button was clicked.
        end_time = time.time()

        # Calculate how much time has passed.
        elapsed_time = end_time - self.start_time

        # Calculate the absolute difference between the player's time and the target time.
        difference = abs(self.target_time - elapsed_time)

        # --- Provide Feedback Based on the Difference ---
        if difference < 0.5:
            feedback = f"Wow! You were {difference:.2f} seconds off. Excellent timing!"
        elif difference < 1:
            feedback = f"Good job! You were {difference:.2f} seconds off. You did okay!"
        else:
            feedback = f"You can do it better! You were {difference:.2f} seconds off."

        # Update the result label with the feedback message.
        # The 'f' before the string is called an f-string, it's an easy way to format strings.
        # The ':.2f' rounds the number to 2 decimal places.
        self.result_label.config(text=feedback)

        # Enable the 'Start' button to allow playing another round.
        self.start_button.config(state=tk.NORMAL)
        # Disable the 'Stop' button until a new game starts.
        self.stop_button.config(state=tk.DISABLED)


# --- Main execution block ---
# This is the entry point of our program.
if __name__ == "__main__":
    # Create the main window for the application.
    root = tk.Tk()

    # Create an instance of our WaitingGame class.
    # This automatically calls the __init__ method to set up the game.
    my_game = WaitingGame(root)

    # Start the tkinter event loop. This makes the window appear and wait for user actions (like button clicks).
    # The program will stay in this loop until the window is closed.
    root.mainloop()
