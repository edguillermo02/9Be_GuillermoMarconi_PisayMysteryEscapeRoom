from escape_puzzle import EscapePuzzle

class CipherPuzzle(EscapePuzzle):
        def __init__(self):
            super().__init__("Cipher Terminal", "PISAY", False, 0)

        def display_puzzle(self):
              print("===== CIPHER TERMINAL =====")
              print("Decode the encrypted message:")
              print("QJTBZ")
              print("Hint: Move each letter one position backward in the alphabet.")
              
        def check_answer(self, user_answer):
                clean_answer = user_answer.strip().upper()
                while not self.__solved and not self.is_locked_out():
                    if self.is_correct(clean_answer):
                        self.mark_solved()
                        print("Correct! You've solved the Cipher Puzzle.")
                        return True
                    else:
                        self.record_attempt()
                        if self.is_locked_out():
                            print("Too many incorrect attempts. The puzzle is now locked.")
                            return False
                        else:
                            print(f"Incorrect answer. You have {3 - self.get_attempts()} attempts left.")
                            return False
                        