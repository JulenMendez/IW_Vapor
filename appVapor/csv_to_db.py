import csv, os
from datetime import date
from . import models



DIR_PATH:str = os.path.join("appVapor", "initialData")


def tag_to_db() -> None:
    tag_file = open(os.path.join(DIR_PATH, "tags.csv"), "r", encoding="UTF-8", newline="")

    tag_csv = csv.reader(tag_file, dialect="excel")

    next(tag_csv)
    for line in tag_csv:
        models.Tag.objects.create(
            name=line[0],
            description=line[1] 
        )


    tag_file.close()
    



def dev_to_db() -> None:
    dev_file = open(os.path.join(DIR_PATH, "devs.csv"), "r", encoding="UTF-8", newline="")

    dev_csv = csv.reader(dev_file, dialect="excel")

    next(dev_csv)
    for line in dev_csv:
        models.Dev.objects.create(
            name=line[0],
            description=line[1] 
        )

    dev_file.close()




def convert_month(month:str) -> str:
    match month:
        case "ene":
            return "01"
        case "feb":
            return "02"
        case "mar":
            return "03"
        case "abr":
            return "04"
        case "may":
            return "05"
        case "jun":
            return "06"
        case "jul":
            return "07"
        case "ago":
            return "08"
        case "sep":
            return "09"
        case "oct":
            return "10"
        case "nov":
            return "11"
        case "dic":
            return "12"
        
        case _:
            return ""
        


def parse_date(date_str:str) -> date:
    date_list:list[str] = date_str.split(" ")

    date_list[1] = convert_month(date_list[1])

    if len(date_list[0]) == 1:
        date_list[0] = "0" + date_list[0]

    iso_date_str = "-".join(date_list[::-1])

    return date.fromisoformat(iso_date_str)



def parse_price(price_str:str) -> int:
    price_list:list[str] = price_str[:-1].split(",")
    return int(price_list[0])* 100 + int(price_list[1])



def game_to_db() -> None:
    game_file = open(os.path.join(DIR_PATH, "games.csv"), "r", encoding="UTF-8", newline="")

    game_csv = csv.reader(game_file, dialect="excel")

    next(game_csv)
    for line in game_csv:
        dev = models.Dev.objects.get(name=line[0])

        a = line[6]
        if(a == ""):
            a = 0
        
        game = models.Game.objects.create(
            title=line[2],
            short_description=line[3],
            price=parse_price(line[4]),
            realese_date=parse_date(line[5]),
            dev=dev,
            discount=a,
        )

        for tag_name in line[7:]:
            if tag_name == "": continue

            tag = models.Tag.objects.get(name=tag_name)
            game.tags.add(tag)
        
        game.save()

    game_file.close()


def user_to_db() -> None:
    user_file = open(os.path.join(DIR_PATH, "users.csv"), "r", encoding="UTF-8", newline="")
    user_csv = csv.reader(user_file, dialect="excel")

    next(user_csv)
    for line in user_csv:
        models.User.objects.create(
            username=line[0],
            password=line[1]
        )

    user_file.close()



def comment_to_db():
    comment_file = open(os.path.join(DIR_PATH, "coments.csv"), "r", encoding="UTF-8", newline="")
    comment_csv = csv.reader(comment_file, dialect="excel")

    next(comment_csv)

    for line in comment_csv:

        models.Comment.objects.create(
            user = models.User.objects.get(username=line[1]),
            game = models.Game.objects.get(title=line[2]),

            recomended = line[5],
            text = line[3],
            hours_played = int(line[6]),
            date = parse_date(line[4])
        )



    comment_file.close()








def main() -> None:
    tag_to_db()
    dev_to_db()
    game_to_db()
    user_to_db()
    comment_to_db()








