
import re
from email import policy
from email.parser import Parser


def parse_email(raw_email):

    message = Parser(policy=policy.default).parsestr(raw_email)

    sender = message.get("From", "")
    subject = message.get("Subject", "")

    body = ""

    if message.is_multipart():
        for part in message.walk():
            if part.get_content_type() == "text/plain":
                body += part.get_content()
    else:
        body = message.get_content()

    urls = re.findall(
        r'https?://[^\s<>"\']+',
        body
    )

    return {
        "sender": sender,
        "subject": subject,
        "body": body,
        "urls": urls,
        "full_text": subject + " " + body
    }

