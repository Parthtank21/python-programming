# WAP to ask the user to enter names of their 3 favorite movies & store them in a list

mov1 = input("Enter 1st favorite movie: ")
mov2 = input("Enter 2st favorite movie: ")
mov3 = input("Enter 3st favorite movie: ")

favorite_movies = []
favorite_movies.extend([mov1, mov2, mov3])
print(favorite_movies)