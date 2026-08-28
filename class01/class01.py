# Lesson 1 - Hello World
# Concepts: print(), creating and changing variables, input()

# ======================================================
# WHAT IS PROGRAMMING?
# ======================================================

# What exactly is programming? Why are we doing this?
# Programming is giving a computer instructions to follow.
# We can use programming to create games, websites, apps, robots, and much more!

# Why is there a # in front of these lines?
# A line beginning with # is called a COMMENT.
# Python ignores comments when it runs our program.

# How do I undo this effect?
# Remove the # at the beginning of a line.
# This is called "uncommenting" the line.


# ======================================================
# HELLO WORLD
# ======================================================

print("Hello World!")

# What do you think will happen when I uncomment the line above and run it?
# "Hello World" appears in terminal


# ======================================================
# CONCEPT 1: print()
# ======================================================

# print() tells Python to display something on the screen.

# Try:
print("This is my 1st line.")
print("This is my 2nd line.")


# ------------------------------------------------------
# TASK 1: ABOUT YOU
# ------------------------------------------------------

# Tell Python more about yourself!

# Display:
# 1. Your name
# 2. Something you like
# 3. Something you want to build with code

# Example:

print("Tiffany")
print("Playing video games")
print("I want to build a racing game")


# ------------------------------------------------------
# MINI CHALLENGE 1: PRINT A BLANK LINE
# ------------------------------------------------------

# How could you print a blank line between these two messages?

print("Above")
print()
print("Below")

# Try changing the code above!


# ======================================================
# CONCEPT 2: VARIABLES
# ======================================================

# Try:

player = "Alex"
score = 10

print(player)
print(score)


# What do you think "player" means?
# the name of the person who plays the game. The computer will remember this information.

# What is a variable?
#
# A variable is a name we give to some information that we want
# the computer to remember.


# What does = mean?
#
# = tells Python to store a value inside a variable.

# For example:

player = "Steve"

# This stores "Steve" inside the variable called player.


# Can I change a variable after I create it?
#
# Let's find out!

player = "Steve"
print(player)

player = "Alex"
print(player)


# What do you think Python will display?
# First displays Steve. The second one will display Alex.


# ------------------------------------------------------
# TASK 2: CREATE A MINECRAFT PLAYER
# ------------------------------------------------------

# Create these 3 variables:

# name
# diamonds
# level

# Give each variable a value.

# Example:

name = "Steve"
diamonds = 22
level = 5

# Now use print() to display all 3 variables below:

print(name)
print(diamonds)
print(level)


# ------------------------------------------------------
# MINI CHALLENGE 2: YOU FOUND DIAMONDS!
# ------------------------------------------------------

# Imagine your player goes mining and finds 10 more diamonds.

# Change the value stored in diamonds.

# Then print diamonds again.

# Did you have to create a brand new variable?
# NO.


# ======================================================
# CONCEPT 3: input()
# ======================================================

# So far, WE have decided what information our variables contain.

# For example:

# name = "Steve"

# But what if we want the PERSON USING our program to decide?

# Try:

name = input("What is your name? ")

print(name)


# Run the program.

# What happened?
# Computer reads user's name. Then, it prints name.


# input() lets our program ASK the user for information.

# We can save their answer inside a variable.

# For example:

# player = input("What is your player name? ")

# print("Your player is:")
# print(player)


# ------------------------------------------------------
# TASK 3: MINECRAFT CHARACTER CREATOR
# ------------------------------------------------------

# Let's create a program where the player can make some choices.

# Ask the player:

# 1. What is your player name?
# 2. What biome do you want to start in?
# 3. What item do you want to bring?


# Start here:

player = input("Player name: ")


# Add the biome question below:

biome = input("What biome do you want to start in? ")


# Add the item question below:

item = input("What item do you want to bring ?")


# Now display all of the player's choices.

# print()
# print("YOUR WORLD")
# print("----------")
# print(player)


# Add the biome and item below:




# ------------------------------------------------------
# MINI CHALLENGE 3: PREDICT BEFORE YOU RUN
# ------------------------------------------------------

# DON'T run this code yet!

# First, read it and predict what you think will happen.

# mob = input("Choose a Minecraft mob: ")
# item = input("Choose an item: ")

# print()
# print("A wild mob appeared!")
# print(mob)
# print("You are holding:")
# print(item)


# What do you think the program will do?
#


# Now uncomment it and test your prediction!


# ======================================================
# BUG HUNT
# ======================================================

# Programmers make mistakes all the time.

# Mistakes in programs are often called BUGS.

# Finding and fixing bugs is called DEBUGGING.

# Can you find the problem in each example BEFORE running it?


# ------------------------------------------------------
# BUG 1
# ------------------------------------------------------

# print("Welcome to Minecraft!)


# What is wrong?
#


# ------------------------------------------------------
# BUG 2
# ------------------------------------------------------

# player = "Steve"

# print(Player)


# What is wrong?
#


# ------------------------------------------------------
# BUG 3
# ------------------------------------------------------

# biome = input("Choose a biome: ")

# print(biomee)


# What is wrong?
#


# ------------------------------------------------------
# BUG 4
# ------------------------------------------------------

# This program actually runs!

# But does it do what we want?

# diamonds = 10

# print("diamonds")


# What will Python display?

# 10

# OR

# diamonds


# Why?
#


# How would you change the code so Python displays 10?
#


# ======================================================
# FINAL CHALLENGE
# ======================================================

# Without looking back, explain what each of these does.


# 1. print()

# Answer: When the computer displays what you want it to on the screen


# 2. variable

# Answer: A name for something that you can change


# 3. input()

# Answer: When the computer asks you for some information