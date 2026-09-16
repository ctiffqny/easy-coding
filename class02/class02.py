# ======================================================
# LESSON 2 - MAKING DECISIONS
# ======================================================
#
# Concepts:
#
# 1. Simple Math
# 2. Comparisons
# 3. if / elif / else
#
# ======================================================


# ======================================================
# QUICK RECAP
# ======================================================

# From Lesson 1:


# print() displays information on the screen.


# A variable stores information.


# input() asks the user for information.


# Quick warm-up:

# name = input("What is your name? ")
# score = 10

# print(name)
# print(score)


# ======================================================
# CONCEPT 1: SIMPLE MATH
# ======================================================

# We just saw an example with diamonds on the slides.


# Start with:

# diamonds = 3


# Then we find 4 more diamonds:

# diamonds = diamonds + 4


# Try it:

diamonds = 3
diamonds = diamonds + 4

print(diamonds)


# What number should Python display?
# 7


# ======================================================
# HOW DOES THIS WORK?
# ======================================================

# Look at:

# diamonds = diamonds + 4


# This might look strange at first.


# Python looks at the RIGHT SIDE first.


# diamonds currently stores:

# 3


# So Python calculates:

# 3 + 4


# That gives:

# 7


# Then Python stores 7 back inside diamonds.


# ======================================================
# MATH OPERATORS
# ======================================================

# Python can do math.


# +   add


# -   subtract


# *   multiply


# /   divide


# Try:

score = 10

score = score + 5

print(score)


# What should score be now?
# 15


# Then:

score = score - 3

print(score)


# What should score be now?
# 12


# ======================================================
# TASK 1: UPDATE THE SCORE
# ======================================================

# Start with 20 points.


# score = 20


# Then:

# Gain 10 points.

# Lose 5 points.

# Print your final score.


# Write your code below:

score = 20 + 10 - 5
print(score)


# ======================================================
# MINI CHALLENGE 1: PREDICT BEFORE RUNNING
# ======================================================

# DON'T RUN THIS YET.


coins = 10

coins = coins + 8

coins = coins - 3

print(coins)


# What will Python display?
#
# Prediction: 10 + 8 - 3 = 15
#


# Now run it.


# Were you right?
#


# ======================================================
# CONCEPT 2: COMPARISONS
# ======================================================

# So far, we have told Python to DO things.


# Store this value.

# Add these numbers.

# Print this message.


# But Python can also CHECK things.


# For example:


# Is my score equal to 10?


# Do I have more than 5 diamonds?


# Is my health below 20?


# These are called COMPARISONS.


# A comparison asks Python a question.


# Python answers with:

# True

# or

# False


# ======================================================
# = AND == ARE DIFFERENT
# ======================================================

# Look at this:


# score = 10


# We already know what this does.


# = means:

# STORE a value.


# It tells Python:

# "Put 10 inside score."


# ------------------------------------------------------


# Now look at this:


# score == 10


# == means:

# COMPARE two things.


# It asks Python:

# "Is score equal to 10?"


# Easy way to remember:


# =     STORE


# ==    CHECK


# ======================================================
# TRY IT
# ======================================================

score = 10

print(score == 10)


# Before running it:

# What do you think Python will display?
# 20


# Run it.


# You should see either:

# True

# or

# False


# Why did Python give that answer?
# 


# ======================================================
# TRUE AND FALSE
# ======================================================

# Try both:


score = 10

print(score == 10)

print(score == 20)


# Predict before running:


# score == 10
#
# True or False?
# True


# score == 20
#
# True or False?
# False


# Now run it.


# ======================================================
# COMPARISON 1: ==
# ======================================================

# == means:

# EQUAL TO


# Example:


# diamonds = 7

# print(diamonds == 7)


# Python is asking:

# "Is diamonds equal to 7?"


# ------------------------------------------------------


# Try:


# diamonds = 7

# print(diamonds == 3)


# What should Python answer?
#


# ======================================================
# TASK 2: == PREDICTIONS
# ======================================================

# DON'T RUN THESE YET.


# level = 8


# print(level == 8)
#
# Prediction:
#


# print(level == 10)
#
# Prediction:
#


# print(level == 5)
#
# Prediction:
#


# Now uncomment them and check.


# ======================================================
# COMPARISON 2: !=
# ======================================================

# != means:

# NOT EQUAL TO


# Think of the ! as meaning:

# NOT


# Example:


# player = "Alex"

# print(player != "Steve")


# Python is asking:

# "Is Alex NOT equal to Steve?"


# What should the answer be?
# True


# ------------------------------------------------------


# Now:


# player = "Alex" -> player's name IS Alex

# print(player != "Alex") -> we want python to 
# check whether "player doesn't equal to Alex" is true)


# What should the answer be?
# False


# ======================================================
# COMPARISON 3: >
# ======================================================

# > means:

# GREATER THAN


# Example:


# diamonds = 7

# print(diamonds > 5)


# Python asks:

# "Is 7 greater than 5?"


# What should the answer be?
# True


# ------------------------------------------------------


# Try:


diamonds = 7

print(diamonds > 20)


# True or False?
# False


# ======================================================
# COMPARISON 4: <
# ======================================================

# < means:

# LESS THAN


# Example:


# health = 4

# print(health < 10)


# Python asks:

# "Is 4 less than 10?"


# True or False?
# True


# ------------------------------------------------------


# Try:


health = 4

print(health < 2)


# True or False?
# False


# ======================================================
# COMPARISON CHEAT SHEET
# ======================================================

# ==    equal to


# !=    not equal to


# >     greater than


# <     less than


# Every one of these asks Python a QUESTION.


# The answer is:

# True

# or

# False


# ======================================================
# TASK 3: TRUE OR FALSE?
# ======================================================

# DON'T RUN THE CODE YET.


# score = 20


# 1.

# score > 10
#
# Prediction:
#


# 2.

# score < 10
#
# Prediction:
#


# 3.

# score == 20
#
# Prediction:
#


# 4.

# score != 20
#
# Prediction:
#


# 5.

# score != 100
#
# Prediction:
#


# Now test all five using print().


# Write your code below:






# ======================================================
# MINI CHALLENGE 2: MAKE IT FALSE
# ======================================================

# Look at:


# diamonds = 10

# print(diamonds > 5)


# This gives:

# True


# Change ONLY ONE NUMBER so that Python gives:

# False


# Try it below:






# ======================================================
# MINI CHALLENGE 3: MAKE IT TRUE
# ======================================================

# Look at:


# score = 30

# print(score == 50)


# This gives:

# False


# Change ONLY ONE THING so that Python gives:

# True


# Try it below:






# ======================================================
# WATCH OUT!
# ======================================================

# Look at:


# diamonds = 5

# print(diamonds > 5)


# Is 5 GREATER THAN 5?


# Prediction:
#


# Run it.


# > only means GREATER THAN.


# It does NOT include equal.


# ======================================================
# BONUS COMPARISON: >=
# ======================================================

# >= means:

# GREATER THAN (>) OR EQUAL TO (==)


# Try:


diamonds = 5

print(diamonds >= 5)


# What is the output?
# True


# Compare:


# diamonds > 5


# diamonds >= 5


# What is the difference?
# diamonds can be equal to 5 for it to be true if using >=


# ======================================================
# CONCEPT 3: CONDITIONALS
# ======================================================

# We saw on the slides that a program can
# choose between different paths.


# Now we are going to make Python do it.


# ======================================================
# if
# ======================================================

# Start with:


score = 20


# Now:


if score > 50:
    print("That's a big number!")


# Run it.


# What did Python print?
# "That's a big number!"


# ======================================================
# WHAT IS PYTHON DOING?
# ======================================================

# Look at the condition:


# score > 50


# We JUST learned what this does.


# It gives Python either:

# True

# or

# False


# So when Python sees:


# if score > 50:


# it is basically asking:


# "Is score > 50 True?"


# If YES:

# Python runs the code underneath.


# ======================================================
# TRY CHANGING THE VARIABLE
# ======================================================

# Change:


# score = 100


# to:


# score = 20


# Run the program again.


# Did the message appear?
# NO


# Why not?
# We don't have an "else" condition.


# ======================================================
# INDENTATION
# ======================================================

# Look carefully:


# if score > 50:
#     print("That's a big number!")


# There are TWO important things here.


# 1. The colon :


# if score > 50:
#
#              ^


# 2. The spaces before print()


#     print("That's a big number!")
#
# ^^^^


# These spaces are called INDENTATION.


# They tell Python:

# "This line belongs inside the if statement."


# ======================================================
# TASK 4: CREATE AN if STATEMENT
# ======================================================

# Start with:


# coins = 20


# If coins is greater than 10:


# print:


# "You can buy the item!"


# Write your code below:

coins = 5
if coins > 10:
    print("You can buy the item!")


# Now change coins to 5.


# What happens?
# Nothing happens.


# ======================================================
# else
# ======================================================

# An if statement gives Python one path.


# But sometimes we want another path
# when the condition is False.


# That's what else does.


# Try:


coins = 5

if coins > 10:
    print("You can buy the item!")
else:
    print("You need more coins!")


# Run it.


# ------------------------------------------------------


# Now change:


# coins = 5


# Run it again.


# What changed?
# Output is now "You need more coins!"


# ======================================================
# TASK 5: PASS OR TRY AGAIN
# ======================================================

# Start with:


# score = 80


# If score is greater than 50:


# print:

# "You passed!"


# Otherwise:


# print:

# "Try again!"


# Write your code below:






# Test it using:


# score = 80


# and then:


# score = 30


# ======================================================
# COMBINING input() + if
# ======================================================

# Now we can combine what we learned
# in Lesson 1 and Lesson 2.


# Try:


answer = input("Do you enter the cave? ")


if answer == "yes":
    print("You enter the cave...")
else:
    print("You walk away.")


# Run the program.


# First type:

# yes


# Run it again.


# This time type:

# no


# What changed?
# The output changes from "You enter the cave..." to "You walk away."


# ======================================================
# WHY DID WE USE == ?
# ======================================================

# Look at:


# answer == "yes"


# Are we storing something?


# No.


# We are ASKING Python:


# "Is answer equal to yes?"


# That is why we use:

# ==


# NOT:

# =


# ======================================================
# IMPORTANT: CAPITAL LETTERS MATTER
# ======================================================

# Try entering:


# Yes


# instead of:


# yes


# What happened?
# It will treat it as False for the condition above


# Python treats these as different:


# "yes"


# "Yes"


# "YES"


# ======================================================
# elif
# ======================================================

# if and else give us two paths.


# But what if we want THREE or more?


# We can use:


# elif


# You can read elif as:


# "Otherwise, check this."


# Try:


direction = input("Choose left, right, or forward: ")


if direction == "left":
    print("You found treasure!")

elif direction == "right":
    print("You found a village!")

else:
    print("You found a mysterious cave!")


# ======================================================
# TEST EVERY PATH
# ======================================================

# Run the program three times.


# Try:

# left


# Then:

# right


# Then:

# forward


# What happened each time?
# The output is different.


# ======================================================
# TASK 6: CHOOSE A DOOR
# ======================================================

# Ask the player:


# "Choose a door: red, blue, or green"


# If they choose:

# red


# Create one outcome.


# If they choose:

# blue


# Create another outcome.


# Otherwise:


# Create a third outcome.


# Start here:


# door = input("Choose a door: red, blue, or green: ")


# Finish below:

door = input("Choose a door: red, blue, or green: ")

if door == "red":
    print("You found treasure!")
elif door == "blue":
    print("You got full marks in all your exams.")
else:
    print("You fail all your exams.")




# ======================================================
# MINI CHALLENGE 4: PREDICT THE PATH
# ======================================================

# DON'T RUN THIS YET.


# health = 4


# if health > 5:
#     print("READY")
# else:
#     print("HEAL FIRST")


# What will Python print?
#


# Why?
#


# Now run it.


# ======================================================
# MINI CHALLENGE 5: CHANGE ONE THING
# ======================================================

# Change ONLY ONE thing in the program above
# so that it prints:


# READY


# What did you change?
#


# ======================================================
# BUG HUNT
# ======================================================


# ------------------------------------------------------
# BUG 1
# ------------------------------------------------------


# score = 10


# if score > 5
#     print("You win!")


# What is missing?
#


# ------------------------------------------------------
# BUG 2
# ------------------------------------------------------


# score = 10


# if score > 5:
# print("You win!")


# What is wrong?
#


# ------------------------------------------------------
# BUG 3
# ------------------------------------------------------


# direction = "left"


# if direction = "left":
#     print("You found treasure!")


# Should this be:

# =

# or

# ==


# Why?
#


# ------------------------------------------------------
# BUG 4
# ------------------------------------------------------


# coins = 3


# if coins > 5:
#     print("You can buy it!")
# else
#     print("Not enough coins!")


# What is missing?
#


# ======================================================
# FINAL PREDICTION
# ======================================================

# DON'T RUN THIS YET.


# diamonds = 5


# if diamonds > 5:
#     print("OPEN")

# elif diamonds == 5:
#     print("ALMOST!")

# else:
#     print("LOCKED")


# What will Python print?
#


# Why?
#


# Now run it and check.


# ======================================================
# FINAL CHALLENGE
# ======================================================

# Change diamonds to:

# 10


# What should print?
#


# Change diamonds to:

# 2


# What should print?
#


# ======================================================
# LESSON 2 REVIEW
# ======================================================

# Explain these in your own words.


# 1. What does = do?
#
# Store the value


# 2. What does == do?
#
# Check whether it is true or not


# 3. What does != mean?
#
# Not equal to


# 4. What does > mean?
#
# Greater / larger than


# 5. What does < mean?
#
# Smaller than


# 6. What does if do?
#
# conditional statement. if the condition is true, it happens


# 7. What does elif do?
#
# if the first if statement isn't true, check the statements beginning with elif


# 8. What does else do?
#
# if all conditions are not fulfilled, what will happen


# ======================================================
# BIG IDEA
# ======================================================

# In Lesson 1, Python could:

# DISPLAY information

# STORE information

# ASK the player questions


# Now Python can also:

# CHANGE numbers

# COMPARE information

# MAKE decisions


# That means our programs can start behaving
# differently depending on what happens.


