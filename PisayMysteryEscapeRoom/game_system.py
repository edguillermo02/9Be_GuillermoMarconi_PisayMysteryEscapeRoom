from cipher_puzzle import CipherPuzzle
from code_vault import CodeVault
from logic_puzzle import LogicPuzzle

cipher_terminal = CipherPuzzle()
logic_console = LogicPuzzle()
final_vault = CodeVault()

escape_puzzles = [cipher_terminal, logic_console, final_vault]

def run_puzzle(puzzle):
  puzzle.display_puzzle()
  user_answer = input("Enter answer: ")
  result = puzzle.check_answer(user_answer)
  
  if result == True:
    print("Correct")
  else:
    attempts = puzzle.get_attempts()
    remaining = 3 - attempts
    print("WRONG")
    print("Incorrect attempts:", attempts)
    print("Remaining attempts:", remaining)
    if puzzle.is_locked_out() == True:
      print("SECURITY SAFETY WARNINGG")

  return result

def get_current_puzzle():
  for puzzle in escape_puzzles:
    if puzzle.get_status() == False:
      return puzzle
  return None

def view_progress():
  print("===== PUZZLE PROGRESS =====")
  found_unsolved = False
  number = 1
  
  for puzzle in escape_puzzles:
    if puzzle.get_status() == True:
      status = "SOLVED"
    elif found_unsolved == False:
      found_unsolved = True
      if puzzle.is_locked_out() == True:
        status = "SECURITY LOCKED"
      else:
        status = "AVAILABLE"
    else:
      status = "LOCKED"

    print(str(number) + ".", puzzle.puzzle_name, "-", status)
    number = number + 1
