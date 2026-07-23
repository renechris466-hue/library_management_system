import cv2
import easyocr

reader = easyocr.Reader(
    ['en'],
    gpu=False
)


def extract_text_data(image_path):

    image = cv2.imread(image_path)

    gray = cv2.cvtColor(
        image,
        cv2.COLOR_BGR2GRAY
    )

    gray = cv2.resize(
        gray,
        None,
        fx=2,
        fy=2,
        interpolation=cv2.INTER_CUBIC
    )

    results = reader.readtext(
        gray,
        detail=1,
        paragraph=False
    )

    return results