Types=["MOVIE","SONG","BOOK","GAME"]
DATA_FILE="fav.txt"
DATA_FILE2="want.txt"
def watchLoad():
    watchList=[]
    try:
         with open(DATA_FILE2, "r") as file:
            for lines in file:
                try:
                    parts=lines.strip().split("|")
                    if len(parts) == 2:
                        items={"type": parts[0],"title": parts[1]}
                        watchList.append(items)
                except ValueError:
                    continue
    except FileNotFoundError:
        pass
    return watchList

def load():
    favourites=[]#it will be array of hash
    try:
        with open(DATA_FILE, "r") as file:
            for lines in file:
                try:
                    parts=lines.strip().split("|")
                    if len(parts) == 5:
                        items={"type": parts[0],"title": parts[1],"creator": parts[2],"year": int(parts[3]),"rating": int(parts[4])}
                        favourites.append(items)
                except ValueError:
                    continue
    except FileNotFoundError:
        pass
    return favourites
def save_data(favourites):
    with open(DATA_FILE, "w") as file:
        for item in favourites:
            line=(item["type"]+"|"+item["title"]+"|"+item["creator"]+"|"+str(item["year"])+"|"+str(item["rating"])+"\n")
            file.write(line)
def save_data1(want_list):
    with open(DATA_FILE2, "w") as file:
        for item in want_list:
            line=(item["type"]+"|"+item["title"]+"\n")
            file.write(line)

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
    want_list.append(item)
    save_data1(want_list)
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
    favourite.append(item)
    save_data(favourite)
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
            save_data(favourites)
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
                favourites.pop(i)
                save_data(favourites)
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
        choice=readint("Enter Your Choice between 1 and 11:",1,11)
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
if __name__=="__main__":
    main()