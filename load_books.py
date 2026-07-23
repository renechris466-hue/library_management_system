from database.db import SessionLocal
from models.book import Book

session = SessionLocal()

books = [

    ("One Night @ Call Center", "Chetan Bhagat"),
    ("Revolution Twenty 20", "Chetan Bhagat"),
    ("Half Girlfriend", "Chetan Bhagat"),
    ("One Arranged Murder", "Chetan Bhagat"),
    ("11 rules of life", "Chetan Bhagat"),
    ("400 days", "Chetan Bhagat"),
    ("2 States", "Chetan Bhagat"),

    ("Love Story", "Erich Segal"),
    ("P.S.I Love You", "Cecelia Ahern"),
    ("Chicken Soup", "Jack Canfield"),
    ("Safe Haven", "Nicholas Sparks"),
    ("It Started with a Friend Request", "Sudeep Nagarkar"),
    ("Roads and Tales", "Vazhipokkan"),
    ("Love Stories That Touched My Heart", "Ravinder Singh"),

    ("Life is What You Make It", "Preeti Shenoy"),
    ("Start Living Again", "Saranaya Umakanthan"),
    ("Don't Believe Everything You Think", "Joseph Nguyen"),
    ("Believe in Yourself", "Joseph Murphy"),

    ("Wings of Fire", "APJ Abdul Kalam"),
    ("The Power of Trees", "Peter Wohlleben"),
    ("The Book of Indian Dogs", "S Theodore Baskaran"),
    ("Portrait of a Super Student", "Abhishek Thakore"),

    ("The Gift", "Cecelia Ahern"),
    ("Kalpana Chawla", "Indra Gupta"),
    ("Digital Fortress", "Dan Brown"),

    ("Party Jokes", "Subhash C Sethi"),
    ("Why Men Don't Listen and Women Can't Read Maps", "Allan Barbara Pease"),
    ("Honor Among Thieves", "Jeffrey Archer"),
    ("Asura - Tale of the Vanquished", "Anand Neelakantan"),

    ("Smart Brevity", "Jim VandeHei"),
    ("To Kill a Mocking Bird", "Harper Lee"),
    ("Ponniyin Selvan - Part 3", "Kalki"),

    ("The Silent Patient", "Alex Michaelides"),
    ("Secret of Nagas", "Amish"),
    ("Immortals of Meluha", "Amish"),
    ("Ohh! Gods Are Online", "Reshma N Kalsie")
]

for title, author in books:

    exists = session.query(Book).filter(
        Book.title == title
    ).first()

    if exists:
        continue

    book = Book(
        title=title,
        author=author,
        category="General",
        publisher="",
        isbn="",
        total_copies=1,
        available_copies=1,
        status="Placed in Shelf"
    )

    session.add(book)

session.commit()

print("Books Imported Successfully")

session.close()