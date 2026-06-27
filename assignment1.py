"""CP1404 Assignment 1 - Albums Archive

Name: CHAI HUA
Student ID: jd173833
Date started: 21/06/2026
GitHub URL: https://github.com/your-username/your-repo
"""

from operator import itemgetter

FILENAME = "albums.csv"
REQUIRED = "r"
COMPLETED = "c"


def main():
    """Main function for the albums program."""
    print("Albums Archive 1.0 - by CHAI HUA")
    albums = load_albums()
    save_albums(albums)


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


if __name__ == '__main__':
    main()
