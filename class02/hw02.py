# ======================================================
# HOMEWORK 2 - ROCK PAPER SCISSORS
# ======================================================

# YOUR MISSION:
#
# Build a Rock Paper Scissors game!
#
# The player will choose:
#
# rock
# paper
# scissors
#
# The computer will also have a choice stored
# inside a variable.
#
# Your program must decide whether the player:
#
# WINS
#
# LOSES
#
# or
#
# TIES


# ======================================================
# PART 1: CREATE A GAME TITLE
# ======================================================

# Use print() to create a title for your game.


# Example:

# print("==========================")
# print("   ROCK PAPER SCISSORS")
# print("==========================")


# Create your title below:






# ======================================================
# PART 2: ASK THE PLAYER FOR THEIR NAME
# ======================================================

# Ask the player for their name using input().


# Save their answer inside a variable called:

# player_name


# Example:

# player_name = input("What is your name? ")


# Then welcome them to the game.


# Example:

# print("Welcome", player_name)


# Write your code below:






# ======================================================
# PART 3: ASK THE PLAYER TO CHOOSE
# ======================================================

# Ask the player to choose:

# rock
# paper
# scissors


# Save their answer inside a variable called:

# player_choice


# Example:

# player_choice = input("Choose rock, paper, or scissors: ")


# Write your code below:






# ======================================================
# PART 4: CREATE THE COMPUTER'S CHOICE
# ======================================================

# For now, we are NOT making the computer choose randomly.
#
# We will learn how to do that later!


# Instead, store the computer's choice inside a variable.


# Start with:

# computer_choice = "rock"


# Then display what the computer chose.


# Example:

# print("Computer chose:", computer_choice)


# Write your code below:






# ======================================================
# PART 5: REMEMBER THE RULES
# ======================================================

# ROCK beats SCISSORS


# PAPER beats ROCK


# SCISSORS beats PAPER


# If both players choose the same thing:

# TIE


# ======================================================
# PART 6: COMPUTER CHOSE ROCK
# ======================================================

# Our computer currently has:

# computer_choice = "rock"


# Think about what should happen.


# If the player chooses:

# rock
#
# RESULT:
# TIE


# If the player chooses:

# paper
#
# RESULT:
# PLAYER WINS


# If the player chooses:

# scissors
#
# RESULT:
# PLAYER LOSES


# ======================================================
# PART 7: WRITE THE DECISION
# ======================================================

# Now use what you learned in Lesson 2.


# You will need:

# if

# elif

# else


# Start by thinking about the first choice.


# if player_choice == "rock":
#
#     What should happen?


# Then:


# elif player_choice == "paper":
#
#     What should happen?


# Then:


# elif player_choice == "scissors":
#
#     What should happen?


# Finally:


# else:
#
#     What should happen if the player types
#     something that is NOT:
#
#     rock
#     paper
#     scissors


# Write your code below:









# ======================================================
# PART 8: TEST EVERY POSSIBLE CHOICE
# ======================================================

# A programmer should TEST their program.


# Run your game several times.


# ------------------------------------------------------
# TEST 1
# ------------------------------------------------------

# Enter:

# rock


# What SHOULD happen?
#


# What DID happen?
#


# ------------------------------------------------------
# TEST 2
# ------------------------------------------------------

# Run the program again.


# Enter:

# paper


# What SHOULD happen?
#


# What DID happen?
#


# ------------------------------------------------------
# TEST 3
# ------------------------------------------------------

# Run the program again.


# Enter:

# scissors


# What SHOULD happen?
#


# What DID happen?
#


# ------------------------------------------------------
# TEST 4
# ------------------------------------------------------

# Run the program again.


# Enter something that is NOT a valid choice.


# For example:

# banana


# What happened?
#


# Did your else statement handle it?
#


# ======================================================
# PART 9: MAKE THE OUTPUT LOOK BETTER
# ======================================================

# Make your game easy to read.


# You could make the final result look something like:


# --------------------------
# PLAYER: rock
# COMPUTER: rock
# RESULT: TIE!
# --------------------------


# Remember:

# You can display variables using print().


# Example:

# print("Player chose:", player_choice)

# print("Computer chose:", computer_choice)


# Add your improved output below:






# ======================================================
# PART 10: CUSTOMIZE YOUR GAME
# ======================================================

# Now make the game YOURS.


# Add at least TWO things that make your
# game more interesting.


# Some ideas:


# Add a funny welcome message.


# Give the computer a name.


# Add a message before the computer
# reveals its choice.


# Add a special message when the player wins.


# Add a special message when the player loses.


# Add a special message when there is a tie.


# Make the title more interesting.


# Use symbols such as:

# ==========================

# --------------------------

# **************************


# Or invent your own idea!


# ======================================================
# REQUIREMENTS
# ======================================================

# Before finishing, check that your program has:


# [ ] A game title


# [ ] input()


# [ ] A player_name variable


# [ ] A player_choice variable


# [ ] A computer_choice variable


# [ ] At least one if statement


# [ ] At least one elif


# [ ] An else


# [ ] == comparisons


# [ ] A WIN result


# [ ] A LOSE result


# [ ] A TIE result


# [ ] A message for an invalid choice


# [ ] At least TWO custom additions


# ======================================================
# BUG CHECK
# ======================================================

# Before you finish, check your code carefully.


# ------------------------------------------------------
# CHECK 1: QUOTATION MARKS
# ------------------------------------------------------

# Did you close every quotation mark?


# CORRECT:

# print("You win!")


# WRONG:

# print("You win!)


# ------------------------------------------------------
# CHECK 2: PARENTHESES
# ------------------------------------------------------

# Did you close every parenthesis?


# CORRECT:

# print("You win!")


# WRONG:

# print("You win!"


# ------------------------------------------------------
# CHECK 3: = VS ==
# ------------------------------------------------------

# Remember:


# = means STORE


# == means COMPARE


# When checking the player's choice:


# CORRECT:

# if player_choice == "rock":


# WRONG:

# if player_choice = "rock":


# ------------------------------------------------------
# CHECK 4: COLONS
# ------------------------------------------------------

# Did you add : after:

# if

# elif

# else


# CORRECT:

# if player_choice == "rock":


# ------------------------------------------------------
# CHECK 5: INDENTATION
# ------------------------------------------------------

# The code inside if / elif / else
# needs to be indented.


# CORRECT:

# if player_choice == "rock":
#     print("Tie!")


# WRONG:

# if player_choice == "rock":
# print("Tie!")


# ------------------------------------------------------
# CHECK 6: VARIABLE SPELLING
# ------------------------------------------------------

# Variable names must be spelled the same way
# every time you use them.


# For example:


# player_choice


# is NOT the same as:


# playerchoice


# or:


# Player_choice


# ======================================================
# BONUS CHALLENGE 1: CHANGE THE COMPUTER
# ======================================================

# Right now the computer always chooses:

# rock


# Change:


# computer_choice = "rock"


# to:


# computer_choice = "paper"


# But there is a problem!


# Your old win / lose rules will now be WRONG.


# Think about the rules again:


# ROCK beats SCISSORS


# PAPER beats ROCK


# SCISSORS beats PAPER


# If the computer chooses PAPER:


# What happens if the player chooses rock?
#


# What happens if the player chooses paper?
#


# What happens if the player chooses scissors?
#


# Change your if / elif / else statements
# so the game works correctly when the
# computer chooses paper.


# Test all three choices.


# ======================================================
# BONUS CHALLENGE 2: COMPUTER CHOOSES SCISSORS
# ======================================================

# Now change:


# computer_choice = "paper"


# to:


# computer_choice = "scissors"


# Once again, your win / lose rules
# need to change.


# Think about:


# Player chooses rock:
#
# Who wins?
#


# Player chooses paper:
#
# Who wins?
#


# Player chooses scissors:
#
# Who wins?
#


# Update your if / elif / else statements.


# Then test all three choices:


# rock


# paper


# scissors


# Make sure your game gives the correct result
# for every choice.


# ======================================================
# END OF HOMEWORK 2
# ======================================================

# Nice work!

# Your program can now:

# ASK the player for information

# STORE their choice

# COMPARE different values

# MAKE decisions

# and choose between different outcomes!