from escape_puzzle import EscapePuzzle

class LogicPuzzle(EscapePuzzle):
    def __init__(self):
        super().__init__("Logic Console", "15", False, 0)

    def display_puzzle(self):
        print("===== LOGIC CONSOLE =====")
        print("A security code is multiplied by 3, then increased by 12.")
        print("The result is 57. What is the original security code?")
    
    def check_answer(self, user_answer):
        
        while True:
            try:
                clean_answer = int(user_answer.strip())
                break
            except ValueError:
                print("Invalid input. Please enter a valid integer.")
                user_answer = input("Enter your answer: ")


        while not self.get_status() and not self.is_locked_out():
            if self.is_correct(clean_answer):
                self.mark_solved()
                print("Correct! You've solved the Logic Puzzle.")
                return True
            else:
                self.record_attempt()
                if self.is_locked_out():
                    print("Too many incorrect attempts. The puzzle is now locked.")
                    return False
                else:
                    print(f"Incorrect answer. You have {3 - self.get_attempts()} attempts left.")
                    return False