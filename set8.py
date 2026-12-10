from datetime import date
import sys
import inflect

def main():
    birthdate = input("date of birth: ")

    try:
        birthdate = date.fromisoformat(birthdate)
    except ValueError:
        sys.exit("invalid date format")

        today = date.today()
        difference = today - birthdate

        minutes =round(difference.total_seconds() / 60)

        p =  inflect.engine()
        words = p.number_to_words(minutes, andword="")
        print(words.replace(",","").capitalize() + " minutes")
if __name__ == "__main__":
    main()
