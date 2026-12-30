import re

def mask_pii(text):
    text = re.sub(
        r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b',
        '[EMAIL]',
        text
    )

    text = re.sub(
        r'\b\d{10}\b',
        '[PHONE]',
        text
    )

    text = re.sub(
        r'\b\d{12}\b',
        '[ID_NUMBER]',
        text
    )

    return text


if __name__ == "__main__":
    sample = "Contact me at test@gmail.com or 9876543210"
    print("Original:", sample)
    print("Masked:", mask_pii(sample))