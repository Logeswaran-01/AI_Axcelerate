Types = ["MOVIE", "SONG", "BOOK", "GAME"]
DATA_FILE = "fav.txt"


class FavouriteItem:
    def __init__(self, item_type, title, creator, year, rating):
        self.type = item_type
        self.title = title
        self.creator = creator
        self.year = year
        self.rating = rating


class FavouriteManager:

    def __init__(self):
        self.favourites = []
        self.load()

    def load(self):
        try:
            with open(DATA_FILE, "r") as file:
                for line in file:
                    try:
                        parts = line.strip().split("|")

                        if len(parts) == 5:
                            item = FavouriteItem(
                                parts[0],
                                parts[1],
                                parts[2],
                                int(parts[3]),
                                int(parts[4])
                            )
                            self.favourites.append(item)

                    except ValueError:
                        continue

        except FileNotFoundError:
            pass

    def save_data(self):
        with open(DATA_FILE, "w") as file:
            for item in self.favourites:
                line = (
                    item.type + "|" +
                    item.title + "|" +
                    item.creator + "|" +
                    str(item.year) + "|" +
                    str(item.rating) + "\n"
                )
                file.write(line)

    def readint(self, prompt, low, high):
        while True:
            try:
                value = int(input(prompt))

                if low <= value <= high:
                    return value

                print("Enter a number between", low, "and", high)

            except ValueError:
                print("Invalid input! Enter a number")

    def readStr(self, prompt):
        while True:
            value = input(prompt).strip()

            if value == "":
                print("Input is empty")

            elif "|" in value:
                print("The character | is not allowed")

            else:
                return value

    def isduplicate(self, item_type, title):
        for item in self.favourites:
            if item.type == item_type and item.title.lower() == title.lower():
                return True

        return False

    def add_favourites(self):
        print("\n-- Add Your Favourite --")

        for i in range(len(Types)):
            print(i + 1, ".", Types[i])

        choice = self.readint("Choose your type between 1 and 4: ", 1, 4)

        items_Type = Types[choice - 1]

        title = self.readStr("Enter the title: ")

        if self.isduplicate(items_Type, title):
            print("This favourite already exists")
            return

        creator = self.readStr("Enter the name of creator: ")
        year = self.readint("Enter the year: ", 1, 9999)
        rating = self.readint("Enter your rating (1-10): ", 1, 10)

        item = FavouriteItem(items_Type, title, creator, year, rating)

        self.favourites.append(item)

        self.save_data()

        print("Favourite added successfully!")

    def display_items(self, favourites):
        if len(favourites) == 0:
            print("No favourites found!")
            return

        print("\n{:<8} {:<25} {:<20} {:<8} {:<8}".format(
            "Type", "Title", "Creator", "Year", "Rating"
        ))

        for item in favourites:
            print("{:<8} {:<25} {:<20} {:<8} {:<8}".format(
                item.type,
                item.title,
                item.creator,
                item.year,
                item.rating
            ))

    def view_all(self):
        print("\n------- All Favourites --------")
        self.display_items(self.favourites)

    def search_title(self):
        keyword = self.readStr("Enter the title to search: ").lower()

        result = []

        for item in self.favourites:
            if keyword in item.title.lower():
                result.append(item)

        self.display_items(result)

    def filter_type(self):
        for i in range(len(Types)):
            print(i + 1, ".", Types[i])

        choice = self.readint("Choose type between 1 and 4: ", 1, 4)

        selected_type = Types[choice - 1]

        result = []

        for item in self.favourites:
            if item.type == selected_type:
                result.append(item)

        self.display_items(result)

    def show_top_five(self):
        for i in range(len(Types)):
            print(i + 1, ".", Types[i])

        choice = self.readint("Choose type between 1 and 4: ", 1, 4)

        selected_type = Types[choice - 1]

        result = []

        for item in self.favourites:
            if item.type == selected_type:
                result.append(item)

        result = sorted(
            result,
            key=lambda x: (x.rating, x.year),
            reverse=True
        )

        print("\n----- Top 5", selected_type, "-------")

        print("{:<6} {:<25} {:<8} {:<8}".format(
            "Rank", "Title", "Year", "Rating"
        ))

        for i in range(min(5, len(result))):
            rank = result[i]

            print("{:<6} {:<25} {:<8} {:<8}".format(
                i + 1,
                rank.title,
                rank.year,
                rank.rating
            ))

    def show_statistics(self):
        print("\n--- COLLECTION STATISTICS ---")

        print("{:<10} {:<10} {:<15}".format(
            "Type", "Items", "Average Rating"
        ))

        for item_type in Types:
            count = 0
            total = 0

            for item in self.favourites:
                if item.type == item_type:
                    count += 1
                    total += item.rating

            average = round(total / count, 1) if count > 0 else 0

            print("{:<10} {:<10} {:<15}".format(
                item_type, count, average
            ))

    def edit_rating(self):
        title = self.readStr("Enter title to edit: ").lower()

        found = False

        for item in self.favourites:
            if item.title.lower() == title:

                print("Current rating:", item.rating)

                item.rating = self.readint(
                    "Enter new rating (1-10): ", 1, 10
                )

                self.save_data()

                print("Rating updated successfully!")

                found = True
                break

        if not found:
            print("Favourite not found!")

    def delete_favourite(self):
        title = self.readStr("Enter title to delete: ").lower()

        for i in range(len(self.favourites)):

            if self.favourites[i].title.lower() == title:

                print("Found:", self.favourites[i].title)

                confirm = input(
                    "Confirm deletion (Y/N): "
                ).strip().lower()

                if confirm == "y":
                    self.favourites.pop(i)

                    self.save_data()

                    print("Favourite deleted successfully!")

                else:
                    print("Deletion cancelled!")

                return

        print("Favourite not found!")

    def main(self):
        while True:

            print("\n============================")
            print("   FAVOURITE COLLECTION MANAGER")
            print("============================")

            print("1. Add Favourite")
            print("2. View All Favourites")
            print("3. Search by Title")
            print("4. Filter by Type")
            print("5. Show Top 5 Items")
            print("6. Show Statistics")
            print("7. Edit Rating")
            print("8. Delete Favourite")
            print("9. Exit")

            choice = self.readint(
                "Enter Your Choice between 1 and 9: ", 1, 9
            )

            if choice == 1:
                self.add_favourites()

            elif choice == 2:
                self.view_all()

            elif choice == 3:
                self.search_title()

            elif choice == 4:
                self.filter_type()

            elif choice == 5:
                self.show_top_five()

            elif choice == 6:
                self.show_statistics()

            elif choice == 7:
                self.edit_rating()

            elif choice == 8:
                self.delete_favourite()

            elif choice == 9:
                print("Thank you for using Favourite List Manager!")
                break


if __name__ == "__main__":
    manager = FavouriteManager()
    manager.main()