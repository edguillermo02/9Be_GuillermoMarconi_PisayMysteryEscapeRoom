from escape_puzzle import EscapePuzzle

class CodeVault(EscapePuzzle):

  def __init__(self):
    super().__init__("Final Security Lock", "5152", False, 0)

  def display_puzzle(self):
    print("===== FINAL SECURITY LOCK =====")
    print()
    print("Combine the following clues:")
    print()
    print("1. Number of letters in the decoded message from Puzzle 1.")
    print()
    print("2. Original security code from Puzzle 2.")
    print()
    print("3. Number of puzzles before this vault.")
    print()
    print("Enter the final four-digit code.")


  def check_answer(self, user_answer):
    if self.get_status() == True:
      return True
    if self.is_locked_out() == True:
      return False

    answer = ""
    for letter in str(user_answer):
      if letter != " ":
        answer = answer + letter

    if len(answer) != 4:
      self.record_attempt()
      return False
    for letter in answer:
      if letter not in "0123456789":
        self.record_attempt()
        return False
    if self.is_correct(answer) == True:
      self.mark_solved()
      return True
    else:
      self.record_attempt()
      return False

