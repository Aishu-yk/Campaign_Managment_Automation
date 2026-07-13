import random
import string


class RandomData:

    @staticmethod
    def random_campaign_name():

        suffix = ''.join(
            random.choices(
                string.ascii_uppercase + string.digits,
                k=5
            )
        )

        return f"Automation Campaign {suffix}"

    @staticmethod
    def random_message():

        suffix = ''.join(
            random.choices(
                string.ascii_lowercase,
                k=6
            )
        )

        return f"Automated campaign message {suffix}"

    @staticmethod
    def random_email():

        suffix = ''.join(
            random.choices(
                string.ascii_lowercase,
                k=6
            )
        )

        return f"{suffix}@example.com"

    @staticmethod
    def random_number(start=1000, end=9999):

        return random.randint(start, end)