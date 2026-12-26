import os
import mysql.connector
import gradio as gr
from dotenv import load_dotenv

load_dotenv()
Types=["MOVIE","SONG","BOOK","GAME"]
def run(query,values=()):
    connection=mysql.connector.connect(
        host=os.getenv("MYSQL_HOST"),
        user=os.getenv("MYSQL_USER"),
        password=os.getenv("MYSQL_PASSWORD"),
        database=os.getenv("MYSQL_DATABASE")
    )
    cursor=connection.cursor(dictionary=True)
    try:
        cursor.execute(query,values)
        rows=cursor.fetchall() if cursor.with_rows else []
        connection.commit()
        return rows
    finally:
        cursor.close()
        connection.close()
def watchLoad():
    return run("SELECT id, type, title FROM watch_list ORDER BY id")
def load():
    return run("SELECT id, type, title, creator, year, rating FROM favourites ORDER BY id")
def readint(value,name,low,high):
    if value is None or value!=int(value):
        raise gr.Error("Invalid input! Enter a number for "+name)
    if low<=value and value<=high:
        return int(value)
    raise gr.Error(f"Enter a {name} in between {low} and {high}")
def readStr(value,name):
    value=(value or "").strip()
    if value=="":
        raise gr.Error(name+" is empty")
    elif len(value) > 255:
        raise gr.Error(name+" must be 255 characters or fewer")
    elif "|" in value:
        raise gr.Error("The character | is not allowed")
    return value
def isduplicate(favourites,item_type,title):
    for item in favourites:
        if item["type"]==item_type and item["title"].lower()==title.lower():
            return True
    return False
def add_watch_list(items_Type,title):
    title=readStr(title,"Title")
    run("INSERT INTO watch_list (type, title) VALUES (%s, %s)",
        (items_Type, title))
    return "Want list added successfully!", display_want(watchLoad())
def add_favourites(items_Type,title,creator,year,rating):
    title=readStr(title,"Title")
    if isduplicate(load(),items_Type,title):
        return "This favourite already exists"
    creator=readStr(creator,"Creator")
    year=readint(year,"year",1,9999)
    rating=readint(rating,"rating",1,10)
    run("INSERT INTO favourites (type, title, creator, year, rating) VALUES (%s, %s, %s, %s, %s)",
        (items_Type, title, creator, year, rating))
    return "Favourite added successfully!"
def display_want(want_list):
    if len(want_list)==0:
        gr.Info("No watch list found!")
    result=[]
    for favourite in want_list:
        result.append([favourite["type"],favourite["title"]])
    return gr.Dataframe(value=result or None,headers=["Type","Title"])
def display_items(favourites):
    if len(favourites)==0:
        gr.Info("No favourites found!")
    result=[]
    for favourite in favourites:
        result.append([favourite["type"],favourite["title"],favourite["creator"],favourite["year"],favourite["rating"]])
    return gr.Dataframe(value=result or None,headers=["Type","Title","Creator","Year","Rating"])
def view_all():
    return display_items(load())
def view_want():
    return display_want(watchLoad())
def search_title(keyword):
    keyword=readStr(keyword,"Search title").lower()
    result=[]
    for item in load():
        if keyword in item["title"].lower():
            result.append(item)
    return display_items(result)
def search_type(keyword):
    keyword=readStr(keyword,"Type").upper()
    if keyword not in Types:
        gr.Warning("The entered type is not available!")
    result=[]
    for item in load():
        if keyword==item["type"].upper():
            result.append(item)
    return display_items(result)
def filter_type(selected_type):
    result=[]
    for item in load():
        if item["type"]==selected_type:
            result.append(item)
    return display_items(result)
def show_top_five(selected_type):
    result=[]
    for item in load():
        if item["type"]==selected_type:
            result.append(item)
    result=sorted(result,key=lambda x:(x["rating"],x["year"]),reverse=True)
    top=[]
    for i in range(min(5,len(result))):
        rank=result[i]
        top.append([i+1,rank["title"],rank["year"],rank["rating"]])
    return gr.Dataframe(value=top or None,headers=["Rank","Title","Year","Rating"])
def show_statistics():
    favourites=load()
    result=[]
    for item_type in Types:
        count=0
        total=0
        for item in favourites:
            if item["type"]==item_type:
                count+=1
                total+=item["rating"]
        average=round(total/count,1)if count>0 else 0
        result.append([item_type,count,average])
    return gr.Dataframe(value=result,headers=["Type","Items","Average Rating"])
def edit_rating(title,rating):
    title=readStr(title,"Title").lower()
    for item in load():
        if item["title"].lower()==title:
            rating=readint(rating,"rating",1,10)
            run("UPDATE favourites SET rating = %s WHERE id = %s", (rating, item["id"]))
            return f"Rating updated from {item['rating']} to {rating} successfully!"
    return "Favourite not found!"
def delete_favourite(title,confirm):
    title=readStr(title,"Title").lower()
    for item in load():
        if item["title"].lower()==title:
            if not confirm:
                return "Found: "+item["title"]+". Tick 'Confirm deletion' and click Delete again.", False
            run("DELETE FROM favourites WHERE id = %s", (item["id"],))
            return "Favourite deleted successfully!", False
    return "Favourite not found!", False
def main():
    with gr.Blocks(title="Favourite Collection Manager") as demo:
        gr.Markdown("# Favourite Collection Manager")

        with gr.Tab("Add Favourite"):
            add_type=gr.Dropdown(Types,label="Type")
            add_title=gr.Textbox(label="Title")
            add_creator=gr.Textbox(label="Creator")
            add_year=gr.Number(label="Year",value=None)
            add_rating=gr.Slider(1,10,value=5,step=1,label="Rating")
            add_button=gr.Button("Add Favourite")
            add_message=gr.Textbox(label="Message")
            add_button.click(add_favourites,[add_type,add_title,add_creator,add_year,add_rating],add_message)

        with gr.Tab("View All") as view_tab:
            all_table=gr.Dataframe(interactive=False)
            view_tab.select(view_all,None,all_table)

        with gr.Tab("Search by Title"):
            title_box=gr.Textbox(label="Title to search")
            title_button=gr.Button("Search")
            title_table=gr.Dataframe(interactive=False)
            title_button.click(search_title,title_box,title_table)

        with gr.Tab("Filter by Type"):
            filter_box=gr.Dropdown(Types,label="Type",value=None)
            filter_table=gr.Dataframe(interactive=False)
            filter_box.input(filter_type,filter_box,filter_table)

        with gr.Tab("Top 5"):
            top_box=gr.Dropdown(Types,label="Type",value=None)
            top_table=gr.Dataframe(interactive=False)
            top_box.input(show_top_five,top_box,top_table)

        with gr.Tab("Statistics") as stats_tab:
            stats_table=gr.Dataframe(interactive=False)
            stats_tab.select(show_statistics,None,stats_table)

        with gr.Tab("Edit Rating"):
            edit_title=gr.Textbox(label="Title")
            edit_value=gr.Slider(1,10,value=5,step=1,label="New rating")
            edit_button=gr.Button("Update Rating")
            edit_message=gr.Textbox(label="Message")
            edit_button.click(edit_rating,[edit_title,edit_value],edit_message)

        with gr.Tab("Delete"):
            delete_title=gr.Textbox(label="Title")
            delete_confirm=gr.Checkbox(label="Confirm deletion")
            delete_button=gr.Button("Delete")
            delete_message=gr.Textbox(label="Message")
            delete_button.click(delete_favourite,[delete_title,delete_confirm],[delete_message,delete_confirm])
            delete_title.input(lambda:False,None,delete_confirm)

        with gr.Tab("Search by Type"):
            type_box=gr.Textbox(label="Type (MOVIE, SONG, BOOK, GAME)")
            type_button=gr.Button("Search")
            type_table=gr.Dataframe(interactive=False)
            type_button.click(search_type,type_box,type_table)

        with gr.Tab("Add Watch List"):
            want_type=gr.Dropdown(Types,label="Type")
            want_title=gr.Textbox(label="Title")
            want_button=gr.Button("Add to Watch List")
            want_message=gr.Textbox(label="Message")

        with gr.Tab("Watch List") as want_tab:
            want_table=gr.Dataframe(interactive=False)
            want_tab.select(view_want,None,want_table)

        want_button.click(add_watch_list,[want_type,want_title],[want_message,want_table])

    demo.launch()
if __name__ == "__main__":
    main()