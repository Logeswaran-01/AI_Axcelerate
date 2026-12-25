import os
import mysql.connector
from dotenv import load_dotenv

load_dotenv()

Types=["MOVIE","SONG","BOOK","GAME"]
def watchLoad():
    cursor.execute("SELECT id, type, title FROM watch_list ORDER BY id")
    return cursor.fetchall()


def load():
    cursor.execute("SELECT id, type, title, creator, year, rating FROM favourites ORDER BY id")
    return cursor.fetchall()


def add_watch_list(want_list):
    print("\n--Add Your Favourite")
    for i in range(len(Types)):
        print(i+1,".",Types[i])
    choice=readint("Choose your type between 1 and 4: ",1,4)
    items_Type=Types[choice-1]
    title=readStr("Enter the title: ")
    item={
        "type":items_Type,
        "title":title,
    }
    cursor.execute("INSERT INTO watch_list (type, title) VALUES (%s, %s)",
                   (item["type"], item["title"]))
    connection.commit()
    want_list.append(item)
    print("Want list addedd successfully!")
def readint(prompt,low,high):
    while True:
        try:
            value=int(input(prompt))
            if low<=value and value<=high:
                return value
            print("Enter a number in between",low,"and",high)
    
        except ValueError:
            print("Invalid input! Enter a number")
def readStr(prompt):
    while True:
        value=input(prompt).strip()
        if value=="":
            print("Input is empty")
        elif len(value) > 255:
            print("Input must be 255 characters or fewer")
        elif "|" in value:
            print("The character | is not allowed")
        else:
            return value
def isduplicate(favourites,item_type,title):
    for item in favourites:
        if item["type"]==item_type and item["title"].lower()==title.lower():
            return True
    return False
def add_favourites(favourite):
    print("\n--Add Your Favourite")
    for i in range(len(Types)):
        print(i+1,".",Types[i])
    choice=readint("Choose your type between 1 and 4: ",1,4)
    items_Type=Types[choice-1]
    title=readStr("Enter the title: ")
    if isduplicate(favourite,items_Type,title):
        print("This favourite is already exists")
        return
    creator=readStr("Enter the name of creator: ")
    year=readint("Enter the year: ",1,9999)
    rating=readint("Enter your rating (1-10): ",1,10)
    item={
        "type":items_Type,
        "title":title,
        "creator":creator,
        "year":year,
        "rating":rating
    }
    cursor.execute("INSERT INTO favourites (type, title, creator, year, rating) VALUES (%s, %s, %s, %s, %s)",
                   (item["type"], item["title"], item["creator"], item["year"], item["rating"]))
    connection.commit()
    favourite.append(item)
    print("Favorite addedd successfully!")
def display_want(want_list):
    if len(want_list)==0:
        print("No watch list found!")
        return 
    print("\n{:<8} {:<25}".format(
        "Type","Title"
    ))
    for favourite in want_list:
        print("\n{:<8} {:<25}".format(
                favourite["type"],favourite["title"]
            ))
def display_items(favourites):
    if len(favourites)==0:
        print("No favourites found!")
        return 
    print("\n{:<8} {:<25} {:<20} {:<8} {:<8}".format(
        "Type","Title","Creator","Year","Rating"
    ))
    for favourite in favourites:
        print("\n{:<8} {:<25} {:<20} {:<8} {:<8}".format(
                favourite["type"],favourite["title"],favourite["creator"],favourite["year"],favourite["rating"]
            ))
def view_all(favourites):
    print("\n -------All Favourite--------")
    display_items(favourites)
def search_title(favourites):
    keyword=readStr("Enter the title to search: ").lower()
    result=[]
    for item in favourites:
        if keyword in item["title"].lower():
            result.append(item)
    display_items(result)
def search_type(favourites):
    keyword=readStr("Enter the type to list: ").upper()
    if keyword not in Types:
        print("The entered type is not available!")
    result=[]
    for item in favourites:
        if keyword==item["type"].upper():
            result.append(item)
    display_items(result)
def filter_type(favourites):
    for i in range(len(Types)):
        print(i+1,".",Types[i])
    choice=readint("Choose type between 1 and 4: ",1,4)
    selected_type=Types[choice-1]
    result=[]
    for item in favourites:
        if item["type"]==selected_type:
            result.append(item)
    display_items(result)
def show_top_five(favourites):
    for i in range(len(Types)):
        print(i+1,".",Types[i])
    choice=readint("Choose type between 1 and 4: ",1,4)
    selected_type=Types[choice-1]
    result=[]
    for item in favourites:
        if item["type"]==selected_type:
            result.append(item)
    result=sorted(result,key=lambda x:(x["rating"],x["year"]),reverse=True)
    print("\n -----Top 5",selected_type,"-------")
    print("{:<6} {:<25} {:<8} {:<8}".format("Rank", "Title", "Year", "Rating"))
    for i in range(min(5,len(result))):
        rank=result[i]
        print("{:<6} {:<25} {:<8} {:<8}".format(i+1,rank["title"],rank["year"],rank["rating"]))
def show_statistics(favourites):
    print("\n--- COLLECTION STATISTICS ---")
    print("{:<10} {:<10} {:<15}".format("Type", "Items", "Average Rating"))
    for item_type in Types:
        count=0
        total=0
        for item in favourites:
            if item["type"]==item_type:
                count+=1
                total+=item["rating"]
        average=round(total/count,1)if count>0 else 0
        print("{:<10} {:<10} {:<15}".format(item_type, count, average))
def edit_rating(favourites):
    title=readStr("Enter title to edit: ").lower()
    found=False
    for item in favourites:
        if item["title"].lower()==title:
            print("Current rating:",item["rating"])
            item["rating"]=readint("Enter new rating (1-10): ",1,10)
            cursor.execute("UPDATE favourites SET rating = %s WHERE id = %s", (item["rating"], item["id"]))
            connection.commit()
            print("Rating updated successfully!")
            found=True
            break
    if not found:
        print("Favourite not found!")
def delete_favourite(favourites):
    title=readStr("Enter title to delete: ").lower()
    # type_=read_type()
    for i in range(len(favourites)):
        if favourites[i]["title"].lower()==title:
            print("Found:",favourites[i]["title"])
            confirm = input("Confirm deletion (Y/N): ").strip().lower()
            if confirm=="y":
                cursor.execute("DELETE FROM favourites WHERE id = %s", (favourites[i]["id"],))
                connection.commit()
                favourites.pop(i)
                print("Favourite deleted successfully!")
            else:
                print("Deletion cancelled!")
            return
    print("Favourite not found!")
def main():
    while True:
        favourites=load()
        watchList=watchLoad()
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
        print("9. Search by Type")
        print("10. Add watch list")
        print("11. Display watch list")
        print("12. Exit")
        choice=readint("Enter Your Choice between 1 and 12:",1,12)
        if choice==1:
            add_favourites(favourites)
        elif choice==2:
            view_all(favourites)
        elif choice==3:
            search_title(favourites)
        elif choice==4:
            filter_type(favourites)
        elif choice==5:
            show_top_five(favourites)
        elif choice==6:
            show_statistics(favourites)
        elif choice==7:
            edit_rating(favourites)
        elif choice==8:
            delete_favourite(favourites)
        elif choice==9:
            search_type(favourites)
        elif choice==10:
            add_watch_list(watchList)
        elif choice==11:
            display_want(watchList)
        elif choice==12:
            print("Thank you for using Favourite list Manager!")
            break
if __name__ == "__main__":
    connection=mysql.connector.connect(
        host=os.getenv("MYSQL_HOST"),
        user=os.getenv("MYSQL_USER"),
        password=os.getenv("MYSQL_PASSWORD"),
        database=os.getenv("MYSQL_DATABASE")
    )
    cursor=connection.cursor(dictionary=True)
    try:
        main()
    finally:
        cursor.close()
        connection.close()