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
    if puzzle.get_status() == False and not puzzle.is_locked_out():
      return puzzle
  return None

def view_progress():
  print("===== PUZZLE PROGRESS =====")
  print()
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

def view_attempts():
  print("===== INCORRECT ATTEMPTS =====")
  total = 0

  for puzzle in escape_puzzles:
    attempts = puzzle.get_attempts()
    print(puzzle.puzzle_name + ":", attempts)
    total = total + attempts

  print("----------------------------------")
  print("Total Incorrect Attempts:", total)


def solve_current_puzzle():
  current = get_current_puzzle()

  if current == None:
    print("All puzzles have been solved or are locked out. No puzzles available to solve.")
    print("All puzzles have been solved or are locked out. No puzzles available to solve.")
    return

  if current.is_locked_out() == True:
    print("SECURITY WARNING. This puzzle is locked out. Bye bye.")
    print("SECURITY WARNING. This puzzle is locked out. Bye bye.")
    return

  solved = run_puzzle(current)

  

  
  if solved == True:
    next_puzzle = get_current_puzzle()
    if next_puzzle != None:
      print("Next puzzle is now available.")
    else:
      print("====================================")
      print("ESCAPE SUCCESSFUL!")
      print("You have unlocked the laboratory!")
      print("====================================")
      print("====================================")
      print("ESCAPE SUCCESSFUL!")
      print("You have unlocked the laboratory!")
      print("====================================")
