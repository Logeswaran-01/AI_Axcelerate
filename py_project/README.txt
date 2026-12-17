FAVOURITE COLLECTION MANAGER

Name: Logeswaran B Register Number: 7376252AL159 Project
Title: Favourite List Manager

1. PROJECT DESCRIPTION

Favourite Collection Manager is a Python-based console application that
allows users to maintain a personal collection of favourite movies,
songs, books and games. Users can add, search, filter, view top-rated
items, edit ratings, delete items and view collection statistics. The
collection is stored in a text file so that the data is available when
the program is run again.

2. HOW TO RUN THE PROGRAM

Requirements: - Python 3 installed on your computer.

Steps: 1. Download or clone the project repository. 2. Open the project
folder in a terminal or command prompt. 3. Make sure the Python source
file and fav.txt data file (if it already exists) are in the project
folder. 4. Run the program using:

python filename.py

Replace filename.py with the actual name of the Python source file.

5.  Follow the menu displayed in the terminal and enter the required
    choices.

Note: - The program creates or updates fav.txt in the current working
directory when collection data is saved. - If fav.txt does not exist
when the program starts, the program handles the missing file and starts
with an empty collection.

3. FEATURES COMPLETED

-   Add a favourite item with its type, title, creator, year and rating.
-   Support four item types: Movie, Song, Book and Game.
-   Validate user input, including item type, year and rating.
-   Prevent duplicate entries with the same title and type.
-   Search for items by title (case-insensitive, partial-title search).
-   Filter and display items by type.
-   Display the top five items based on rating.
-   Display statistics, including item counts and average ratings by
    type.
-   Edit the rating of an existing item.
-   Delete an item after user confirmation.
-   Save collection data in fav.txt.
-   Load saved collection data when the program runs.

4. BONUS FEATURES DONE

-   Case-insensitive title searching.
-   Partial-title matching during search.
-   Input validation for empty text, invalid choices and rating ranges.
-   Confirmation before deleting an item.
-   Persistent storage using a text file.
-   Top-five sorting uses the year as a secondary sorting criterion when
    ratings are equal.

5. KNOWN PROBLEMS / LIMITATIONS

-   The application is terminal-based and does not currently provide a
    graphical user interface.
-   The data file uses the pipe character (|) as a field separator. The
    application prevents users from entering this character in text
    fields.
-   If the data file is manually edited and contains invalid records,
    those records may be skipped or may not be handled as expected.
-   The program has not been independently tested against every possible
    input or file-corruption scenario.

6. DATA FILE

The program stores collection records in a file named:

fav.txt

Each record contains: type|title|creator|year|rating

Example: MOVIE|Interstellar|Christopher Nolan|2014|10