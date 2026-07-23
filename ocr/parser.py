import re


def clean_text(text):

    if not text:
        return ""

    return " ".join(
        str(text).split()
    ).strip()


def parse_register(
    ocr_results,
    employee_names=None
):

    cells = []

    for item in ocr_results:

        bbox = item[0]

        text = clean_text(
            item[1]
        )

        if not text:
            continue

        cells.append({

            "text": text,

            "x": int(
                bbox[0][0]
            ),

            "y": int(
                bbox[0][1]
            )

        })

    cells = sorted(
        cells,
        key=lambda c: (
            c["y"],
            c["x"]
        )
    )

    rows = []
    current_row = []

    tolerance = 55

    for cell in cells:

        if not current_row:

            current_row.append(
                cell
            )

            continue

        if abs(
            cell["y"] -
            current_row[0]["y"]
        ) <= tolerance:

            current_row.append(
                cell
            )

        else:

            rows.append(
                current_row
            )

            current_row = [
                cell
            ]

    if current_row:
        rows.append(
            current_row
        )

    records = []

    for row in rows:

        row = sorted(
            row,
            key=lambda r: r["x"]
        )

        book_name = ""
        borrower_name = ""

        all_text = ""

        for cell in row:

            text = cell["text"]

            x = cell["x"]

            all_text += (
                " " + text
            )

            if text.isdigit():
                continue

            # BOOK NAME

            if 150 <= x < 1300:

                if not re.search(
                    r"\d{1,2}[/-]\d{1,2}[/-]\d{2,4}",
                    text
                ):

                    book_name += (
                        " " + text
                    )

            # BORROWER

            elif 1300 <= x < 2100:

                if not re.search(
                    r"\d{1,2}[/-]\d{1,2}[/-]\d{2,4}",
                    text
                ):

                    borrower_name += (
                        " " + text
                    )

        dates = re.findall(
            r"\d{1,2}[/-]\d{1,2}[/-]\d{2,4}",
            all_text
        )

        borrow_date = ""
        return_date = ""

        if len(dates) >= 1:
            borrow_date = dates[0]

        if len(dates) >= 2:
            return_date = dates[1]

        book_name = clean_text(
            book_name
        )

        borrower_name = clean_text(
            borrower_name
        )

        if not book_name:
            continue

        if (
            "book name"
            in book_name.lower()
        ):
            continue

        records.append({

            "book_name":
            book_name,

            "borrower_name":
            borrower_name,

            "borrow_date":
            borrow_date,

            "return_date":
            return_date

        })

    return records