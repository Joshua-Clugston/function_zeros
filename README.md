# Welcome!
## Introduction
This is a project started in a graduate-level coding course. The main goal of this repo is to test different algorithms that approximate a function's zeros to find which ones perform the best.
## What Do You Mean By "Function's Zeros"?
A function has an input and an output. Whenever the output equals 0, the corresponding input is referred to as a function's zero or a function's root. 
Sometimes, algebra can be used to figure out what a function's zero is. However, when those numbers start to become irrational or straight up impossible to solve algebraically, we need something 
else to help us out.
## What Algorithms Are You Testing?
Glad you asked! The algorithms I looked at are Bisection, False Position, and Newton's Method. All of them have their own way of approximating a zero, so I wanted to see which one takes the least 
amount of computing time and fewest iterations.

## Installation
The only Python libraries required for this are NumPy and Pandas, which can be installed by inputting `pip install numpy` and `pip install pandas` into the Python console. `matplotlib.pyplot` was
used to help troubleshoot `false_position.py` but is not required to run that file's main function. It can still be installed with `pip install matplotlib` and then importing the pyplot submodule 
with `import matplotlib.pyplot as plt`.
## Structure
The main file that runs the tests is `time_attack.py`. It draws on functions specified in the other files, so if you clone this repo, make sure all of the files are in the same folder (unless you 
really want to go ahead and input a different path, in which case, all power to you).
## How to Run Tests
In `time_attack.py` there are two main functions: `race()` and `competition()`. `race()` requires an input of a function and an interval, with an optional epsilon parameter. This results in a single
instance measuring all three methods: their computation time, the number of iterations, and their final approximation. `competition()` calls on the `race()` function a variable number of times and
organizes the data of each instance in a panda's DataFrame. NOTE: `competition()` currently only uses random polynomials since that was a Python function I created to generate a function to test each 
algorithm.

The DataFrame from `competition()` can be used for analysis to determine which method did best overall. There are several ways to rank each method, but one way I used was summing up each column and
comparing each method's sum.
