Degrees

A Python program that determines how many "degrees of separation" apart two actors are, based on the "Six Degrees of Kevin Bacon" game. Built as part of CS50’s Introduction to Artificial Intelligence with Python.

Overview

The program treats the problem as a shortest-path search problem, where:
• States are people (actors).
• Actions are movies that connect two actors.
• Path Cost is the number of movies linking the source actor to the target actor.
By utilizing Breadth-First Search (BFS), the algorithm explores connections layer by layer to guarantee the shortest possible path between any two actors in the dataset.

Project Structure

• degrees.py: Contains the main search logic (shortest_path function) and data loading functions.
• util.py: Provides helper data structures (Node, StackFrontier, and QueueFrontier) used to manage the search frontier.
• small/ & large/ (I uploaded only large/ as they instructed us to keep only one of small/ or large/): Directories containing CSV datasets (people.csv, movies.csv, and stars.csv) of varying sizes.

Usage

Run the program from the terminal by specifying the dataset directory (small or large):
bash
python degrees.py large
Use code with caution.
Once the data loads, enter the names of two actors when prompted:
text
Loading data...
Data loaded.
Name: Emma Watson
Name: Jennifer Lawrence
3 degrees of separation.
1: Emma Watson and Brendan Gleeson starred in Harry Potter and the Order of the Phoenix
2: Brendan Gleeson and Michael Fassbender starred in Trespass Against Us
3: Michael Fassbender and Jennifer Lawrence starred in X-Men: First Class
Use code with caution.

Technologies Used

• Language: Python 3
• Concepts: Graph Search, Breadth-First Search (BFS), Frontier & Explored Sets

Acknowledgments

• Starter code and CSV datasets provided by Harvard's CS50AI course.
