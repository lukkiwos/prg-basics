import re


def _read_email():
    with open('email.txt', 'r', encoding='utf-8') as file:
        return file.read()


def email_sender():
    content = _read_email()
    match = re.search(r"From:.*<(.+?)>", content)
    return match.group(1) if match else None


def email_recipient():
    content = _read_email()
    match = re.search(r"To:.*<(.+?)>", content)
    return match.group(1) if match else None


def email_subject():
    content = _read_email()
    match = re.search(r"Subject:\s*(.+)", content)
    return match.group(1).strip() if match else None


def email_body():
    content = _read_email()
    match = re.search(r"\n\n(.*)", content, re.DOTALL)
    return match.group(1).strip() if match else None


if __name__ == "__main__":
    print("Sender:", email_sender())
    print("Recipient:", email_recipient())
    print("Subject:", email_subject())
    print("Body:\n" + email_body())