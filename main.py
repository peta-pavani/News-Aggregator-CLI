from news_fetcher import fetch_news
from database import create_database, insert_news, search_news
from exporter import export_csv, export_excel

create_database()

while True:

    print("\nNEWS AGGREGATOR")
    print("1.Fetch News")
    print("2.Search News")
    print("3.Export CSV")
    print("4.Export Excel")
    print("5.Exit")

    choice = input("Enter Choice : ")

    if choice=="1":

        country=input("Country code (us/in): ")

        news=fetch_news(country)

        insert_news(news)

        print()

        for n in news:

            print("--------------------------------")

            print("Title :",n["title"])

            print("Source:",n["source"])

            print("Date :",n["publishedAt"])

            print()

    elif choice=="2":

        keyword=input("Keyword : ")

        rows=search_news(keyword)

        for row in rows:

            print()

            print("Title :",row[1])

            print("Source:",row[2])

            print("Date :",row[3])

            print("URL :",row[4])

    elif choice=="3":

        export_csv()

    elif choice=="4":

        export_excel()

    elif choice=="5":

        print("Thank You")

        break

    else:

        print("Invalid Choice")