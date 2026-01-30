from database import Database
from film import Film


def main():
    db = Database()

    film1 = Film("The Matrix", 1999)
    film2 = Film("Inception", 2010)

    db.insert(film1)
    db.insert(film2)

    print("Alle film:")
    for film in db.load_all():
        print(film)

    print("\nHent film med id 1:")
    print(db.load(1))

    film1.title = "The Matrix Reloaded"
    db.update(film1)

    db.delete(film2.id)


if __name__ == "__main__":
    main()
