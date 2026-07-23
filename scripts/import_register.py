import argparse
import os
import sys
from pathlib import Path

from rapidfuzz import fuzz

# Ensure project root is on sys.path when running this script directly
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from database.db import SessionLocal
from models.book import Book
from models.employee import Employee
from models.transaction import Transaction
from models.review_queue import ReviewQueue

from ocr.ocr_engine import extract_text
from ocr.parser import parse_register, parse_register_loose, extract_register_candidates


def normalize_book_name(book_name):

    corrections = {

        "OneArrangedMurder":
        "One Arranged Murder",

        "RoadsandTales":
        "Roads and Tales",

        "OneNight@theCallcenter":
        "One Night @ the Call Center",

        "2staes":
        "2 States",

        "atRulesfortife":
        "11 Rules for Life",

        "BelieveinYoursef":
        "Believe in Yourself",

        "LoveStoriesTouchMyHeart":
        "Love Stories Touch My Heart"
    }

    return corrections.get(
        book_name,
        book_name
    )


def normalize_employee_name(name):

    corrections = {

        "ShyamKumaro":
        "Shyam Kumar O",

        "IrfamYuvi":
        "Irfan Yuvi",

        "KarthickPR":
        "Karthick P R",

        "WeyilumaranM":
        "Veyilumaran M",

        "Mohamed Hameent":
        "Mohamed Hameen T"
    }

    return corrections.get(
        name,
        name
    )


def import_register(image_path, expected_return_date=None):

    if not os.path.exists(image_path):
        raise FileNotFoundError(image_path)

    text = extract_text(image_path)

    session = SessionLocal()
    books = session.query(Book).all()
    employees = session.query(Employee).all()

    book_titles = [book.title for book in books]
    employee_names = [employee.name for employee in employees]

    records = parse_register(text)
    if not records:
        records = parse_register_loose(
            image_path,
            book_titles=book_titles,
            employee_names=employee_names,
        )

    if not records:
        records = extract_register_candidates(
            image_path,
            book_titles,
            employee_names,
        )

    saved_count = 0
    review_count = 0

    for record in records:

        book_name = normalize_book_name(
            record.get("book_name", "").strip()
        )

        borrower_name = normalize_employee_name(
            record.get("borrower_name", "").strip()
        )

        borrow_date = record.get("borrow_date", "").strip()

        return_date = record.get("return_date", "").strip()

        # BOOK MATCH

        best_book = None
        best_book_score = 0

        for book in books:

            score = fuzz.token_set_ratio(
                book_name.lower(),
                (book.title or "").lower()
            )

            if score > best_book_score:

                best_book_score = score
                best_book = book

        matched_book = None

        if best_book_score >= 40:

            matched_book = best_book

        # EMPLOYEE MATCH (if not found, auto-add new employee)

        best_employee = None
        best_employee_score = 0

        for employee in employees:
            score = fuzz.token_set_ratio(
                borrower_name.lower(),
                (employee.name or "").lower()
            )
            if score > best_employee_score:
                best_employee_score = score
                best_employee = employee

        matched_employee = None

        # if exact name exists (case-insensitive), prefer it
        lower_map = { (e.name or "").strip().lower(): e for e in employees if e.name }
        if borrower_name.strip().lower() in lower_map:
            matched_employee = lower_map[borrower_name.strip().lower()]
        elif best_employee_score >= 50:
            matched_employee = best_employee
        else:
            # only auto-add reasonable-looking names (avoid single letters / noisy tokens)
            cleaned_name = borrower_name.strip()
            if len(cleaned_name) >= 3 and any(ch.isalpha() for ch in cleaned_name):
                new_emp = Employee(
                    name=cleaned_name,
                    employee_id=None,
                    phone_number=None,
                    email=None,
                    department=None,
                )
                session.add(new_emp)
                session.flush()
                matched_employee = new_emp
                employees.append(new_emp)
            else:
                matched_employee = None

        # REVIEW QUEUE

        if matched_book is None or matched_employee is None:

            review = ReviewQueue(

                book_name=book_name,

                author=(matched_book.author if matched_book else ""),

                borrower_name=borrower_name,

                borrow_date=borrow_date,

                return_date=return_date,

                confidence_score=min(best_book_score, best_employee_score),

                status="Pending"
            )

            session.add(review)

            review_count += 1

            continue

        if borrow_date and not return_date:

            status = "Circulated"

        elif borrow_date and return_date:

            status = "Returned"

        else:

            status = "Placed in Shelf"

        transaction = Transaction(

            book_name=(matched_book.title if matched_book else book_name),

            author=(matched_book.author if matched_book else ""),

            borrower_name=(matched_employee.name if matched_employee else borrower_name),

            phone_number=(matched_employee.phone_number if matched_employee else ""),

            borrow_date=borrow_date,

            expected_return_date=expected_return_date,

            return_date=return_date,

            status=status,

            transaction_type=("Return" if status == "Returned" else "Borrow")
        )

        session.add(transaction)

        saved_count += 1

    session.commit()

    session.close()

    return saved_count, review_count, len(records)


def main():

    parser = argparse.ArgumentParser()

    parser.add_argument("image", help="Path to register image")

    parser.add_argument(
        "--expected-return",
        help="Expected return date to attach to records without a return date",
        default=None
    )

    args = parser.parse_args()

    saved, review, total = import_register(args.image, args.expected_return)

    print(f"Total records processed: {total}")

    print(f"Saved to transactions: {saved}")

    print(f"Sent to review queue: {review}")


if __name__ == "__main__":

    main()
