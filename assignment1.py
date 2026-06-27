"""CP1404 Assignment 1 - Albums Archive

Name: CHAI HUA
Student ID: jd173833
Date started: 21/06/2026
GitHub URL: https://github.com/your-username/your-repo
"""

import random
from operator import itemgetter

FILENAME = "albums.csv"
REQUIRED = "r"
COMPLETED = "c"


def main():
    """Main function for the albums program."""
    print("Albums Archive 1.0 - by CHAI HUA")
    albums = load_albums()
    display_menu()
    choice = input(">>> ").lower()
    while choice != "q":
        if choice == "d":
            display_albums(albums)
        elif choice == "r":
            recommend_album(albums)
        elif choice == "a":
            add_album(albums)
        elif choice == "m":
            complete_album(albums)
        else:
            print("Invalid menu choice")
        display_menu()
        choice = input(">>> ").lower()
    save_albums(albums)
    print("Have a nice day :)")


def load_albums():
    """Read albums from csv file into a list of lists."""
    albums = []
    try:
        with open(FILENAME, "r") as in_file:
            for line in in_file:
                parts = line.strip().split(",")
                parts[2] = int(parts[2])
                albums.append(parts)
    except FileNotFoundError:
        print("Error, albums.csv not found!")
    sort_albums(albums)
    print(str(len(albums)) + " albums loaded from " + FILENAME)
    return albums


def save_albums(albums):
    """Write albums back to the csv file."""
    sort_albums(albums)
    with open(FILENAME, "w") as out_file:
        for album in albums:
            line = album[0] + "," + album[1] + "," + str(album[2]) + "," + album[3]
            out_file.write(line + "\n")
    print(str(len(albums)) + " albums saved to " + FILENAME)


def sort_albums(albums):
    """Sort so required albums come first, then by year."""
    still_need = []
    done = []
    for album in albums:
        if album[3] == REQUIRED:
            still_need.append(album)
        else:
            done.append(album)
    still_need.sort(key=itemgetter(2))
    done.sort(key=itemgetter(2))
    albums.clear()
    for album in still_need:
        albums.append(album)
    for album in done:
        albums.append(album)


def display_menu():
    print("D - Display all albums")
    print("R - Recommend a random album")
    print("A - Add a new album")
    print("M - Mark an album as completed")
    print("Q - Quit")


def display_albums(albums):
    """Show all the albums in a nice list."""
    if len(albums) == 0:
        print("No albums!")
        return
    longest_title = max(len(album[0]) for album in albums)
    still_want = 0
    number = 1
    for album in albums:
        if album[3] == REQUIRED:
            star = "*"
            still_want += 1
        else:
            star = " "
        line = star + str(number) + ". " + album[0].ljust(longest_title) + " by " + album[1]
        print(line + " " + str(album[2]))
        number += 1
    print(str(len(albums)) + " albums in archive. You still want to listen to " +
          str(still_want) + " albums.")


def recommend_album(albums):
    """Pick a random album that still needs to be listened to."""
    still_need = []
    for album in albums:
        if album[3] == REQUIRED:
            still_need.append(album)
    if len(still_need) == 0:
        print("No albums left to listen to!")
    else:
        pick = random.choice(still_need)
        print("Not sure what to listen to next?")
        print("How about... " + pick[0] + " by " + pick[1] + "?")


def add_album(albums):
    """Let the user add a new album."""
    title = input("Title: ")
    while title == "":
        print("Input cannot be blank")
        title = input("Title: ")
    artist = input("Artist: ")
    while artist == "":
        print("Input cannot be blank")
        artist = input("Artist: ")
    year = get_number("Year: ")
    new_album = [title, artist, year, REQUIRED]
    albums.append(new_album)
    sort_albums(albums)
    print(title + " by " + artist + " (" + str(year) + ") added to Albums Archive.")


def complete_album(albums):
    """Change an album from required to completed."""
    has_required = False
    for album in albums:
        if album[3] == REQUIRED:
            has_required = True
    if not has_required:
        print("No required albums.")
        return
    display_albums(albums)
    print("Enter the number of an album to mark as completed")
    finished = False
    while not finished:
        try:
            album_number = int(input(">>> "))
            if album_number <= 0:
                print("Number must be > 0")
            elif album_number > len(albums):
                print("Invalid album number")
            elif albums[album_number - 1][3] == COMPLETED:
                print("You have already completed " + albums[album_number - 1][0])
            else:
                albums[album_number - 1][3] = COMPLETED
                sort_albums(albums)
                print(albums[album_number - 1][0] + " by " + albums[album_number - 1][1] +
                      " completed!")
                finished = True
        except ValueError:
            print("Invalid input; enter a valid number")


def get_number(prompt):
    """Ask for a number and keep asking until it works."""
    valid = False
    while not valid:
        try:
            number = int(input(prompt))
            if number <= 0:
                print("Number must be > 0")
            else:
                valid = True
                return number
        except ValueError:
            print("Invalid input; enter a valid number")


if __name__ == '__main__':
    main()
