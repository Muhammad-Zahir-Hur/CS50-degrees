import csv
import sys

from util import Node, StackFrontier, QueueFrontier

# Maps names to a set of corresponding person_ids
names = {}
'''
names will be of type:
{
'ali':{'100', '104' ....ids of all persons with name alil....}
}
'''

# Maps person_ids to a dictionary of: name, birth, movies (a set of movie_ids)
people = {}
'''
people will be of type:
{
'100':{
name:'Alam',
birth:'20/2/2000',
movies:{ids of all movies the person stars in}
}
}
'''

# Maps movie_ids to a dictionary of: title, year, stars (a set of person_ids)
movies = {}
'''
{'1472829':{
'title':'',
'year':'',
'stars':{ids of all the persons who star in this movie}
}
}

'''


def load_data(directory):
    """
    Load data from CSV files into memory.
    """
    # Load people
    with open(f"{directory}/people.csv", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            
            people[row["id"]] = {
                "name": row["name"],
                "birth": row["birth"],
                "movies": set()
            }
            if row["name"].lower() not in names:
                names[row["name"].lower()] = {row["id"]} # names is a dictionary of sets
            else:
                names[row["name"].lower()].add(row["id"])

    # Load movies
    with open(f"{directory}/movies.csv", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            movies[row["id"]] = {
                "title": row["title"],
                "year": row["year"],
                "stars": set()
            }

    # Load stars
    with open(f"{directory}/stars.csv", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            try:
                people[row["person_id"]]["movies"].add(row["movie_id"])
                movies[row["movie_id"]]["stars"].add(row["person_id"])
            except KeyError:
                pass


def main():
    if len(sys.argv) > 2:
        sys.exit("Usage: python degrees.py [directory]")
    directory = sys.argv[1] if len(sys.argv) == 2 else "large"

    # Load data from files into memory
    print("Loading data...")
    load_data(directory)
    print("Data loaded.")

    source = person_id_for_name(input("Name: "))
    if source is None:
        sys.exit("Person not found.")
    target = person_id_for_name(input("Name: "))
    if target is None:
        sys.exit("Person not found.")

    path = shortest_path(source, target)

    if path is None:
        print("Not connected.")
    else:
        degrees = len(path)
        print(f"{degrees} degrees of separation.")
        path = [(None, source)] + path
        for i in range(degrees):
            person1 = people[path[i][1]]["name"]
            person2 = people[path[i + 1][1]]["name"]
            movie = movies[path[i + 1][0]]["title"]
            print(f"{i + 1}: {person1} and {person2} starred in {movie}")

explored = []

def shortest_path(source, target):
    """
    Returns the shortest list of (movie_id, person_id) pairs
    that connect the source to the target.

    If no possible path, returns None.
    """
    '''
    neighbours is a set of tuples. {(movie_id, person_id), (m2_id, p2_id)}
    '''
    person = Node(source,None,None)
    frontier = QueueFrontier()
    frontier.add(person)
    found = False
    while not found:
        for person in frontier.frontier:
            print('running the for loop')
            explored.append(person)
            frontier.remove()
            print(f'person state is: {person.state}')
            print(f'target id is: {target}')
            print(person.state == target)
            if person.state == target:
                found = True

                path = []
                print( not (person.state == source))
                while not (person.state == source):
                    if not person.parent:
                        break
                    parent = person.parent
                    path.append((person.action, person.state))
                    person = parent
                path.reverse()
                print(f'path is : {path}')
                return path


            else:

                for movie , neighbour in neighbors_for_person(person.state):
                    neighbour_node = Node(neighbour,person, movie)
                    if neighbour_node in frontier.frontier or neighbour_node in explored:
                        pass
                    else:
                        frontier.add(neighbour_node)




            # source_person = people.get(source)
            # target_person = people.get(target)
            # print(source_person)
            # for movie in source_person['movies']:
            #     movie_object = movies.get(movie)
            #     for star in movie_object['stars']:
            #         if star == target_person['name']:
            #             return star
            #         frontier.add(star)




def person_id_for_name(name):
    """
    Returns the IMDB id for a person's name,
    resolving ambiguities as needed.
    """
    person_ids = list(names.get(name.lower(), set()))
    if len(person_ids) == 0:
        return None
    elif len(person_ids) > 1:
        print(f"Which '{name}'?")
        for person_id in person_ids:
            person = people[person_id]
            name = person["name"]
            birth = person["birth"]
            print(f"ID: {person_id}, Name: {name}, Birth: {birth}")
        try:
            person_id = input("Intended Person ID: ")
            if person_id in person_ids:
                return person_id
        except ValueError:
            pass
        return None
    else:
        return person_ids[0]


def neighbors_for_person(person_id):
    """
    Returns (movie_id, person_id) pairs for people
    who starred with a given person.
    """
    print(person_id)
    movie_ids = people[person_id]["movies"]
    neighbors = set()
    for movie_id in movie_ids:
        for person_id in movies[movie_id]["stars"]:
            neighbors.add((movie_id, person_id))
    return neighbors


if __name__ == "__main__":
    main()






