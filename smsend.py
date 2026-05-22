import json
import os
import time
import urllib.error
import urllib.parse
import urllib.request


class Colors:
    RED = '\033[31m'
    GREEN = '\033[32m'
    BLUE = '\033[34m'
    RESET = '\033[0m'


def intro():
    print(f"""{Colors.GREEN}
SMSend - Fast2SMS Notification Sender
{Colors.RESET}
Consent-based Fast2SMS notification sender.
Set FAST2SMS_API_KEY before running this tool.
""")


def cls_scrn():
    if os.name == 'nt':
        os.system('cls')
    else:
        os.system('clear')


def get_fast2sms_api_key():
    api_key = os.getenv('FAST2SMS_API_KEY', '').strip()
    if not api_key:
        raise ValueError('FAST2SMS_API_KEY is not set. Add your Fast2SMS API key before running.')
    return api_key


def normalize_indian_phone(phone):
    cleaned = ''.join(ch for ch in phone if ch.isdigit())
    if cleaned.startswith('91') and len(cleaned) == 12:
        cleaned = cleaned[2:]
    if len(cleaned) != 10:
        raise ValueError('Fast2SMS expects a 10-digit Indian mobile number, without +91.')
    return cleaned


def request_sms(phone, message):
    try:
        phone = normalize_indian_phone(phone)
        data = urllib.parse.urlencode(
            {
                'route': 'q',
                'message': message,
                'language': 'english',
                'numbers': phone,
            }
        ).encode('utf-8')
        request = urllib.request.Request(
            'https://www.fast2sms.com/dev/bulkV2',
            data=data,
            headers={
                'authorization': get_fast2sms_api_key(),
                'Content-Type': 'application/x-www-form-urlencoded',
            },
            method='POST',
        )
        with urllib.request.urlopen(request, timeout=30) as response:
            body = response.read().decode('utf-8')
            try:
                body = json.loads(body)
            except ValueError:
                pass
            print(body)
    except urllib.error.HTTPError as e:
        body = e.read().decode('utf-8')
        print(f"HTTP Error {e.code}: {body}")
    except urllib.error.URLError as e:
        print(f"Network error: {e.reason}")
    finally:
        print('Finished.')


def multi_sms(file_name_phone_num, message):
    print("This sends only to numbers you are authorized to contact.")
    try:
        with open(file_name_phone_num, 'r') as file:
            phone_numbers = [line.strip() for line in file if line.strip()]

        if not phone_numbers:
            print("No phone numbers found.")
            return

        confirm = input(f'Confirm these {len(phone_numbers)} recipients have opted in. Type YES to continue: ')
        if confirm != 'YES':
            print("Operation aborted.")
            return

        for phone in phone_numbers:
            print(f"Sending SMS to {phone}")
            request_sms(phone, message)
            time.sleep(1)

    except Exception as e:
        print(f"An error occurred in multi_sms: {e}")


def begin():
    cls_scrn()
    intro()
    try:
        available_choices = input(
            f'{Colors.BLUE}SELECT BY NUMBER:{Colors.RESET}\n'
            '1. Send ONE SMS.\n'
            '2. Send MULTIPLE SMS to opted-in recipients.\n\n'
            'Choose > '
        )
        message = input('Your custom message: ')

        if available_choices == '1':
            full_number = input('Enter 10-digit Indian mobile number, or +91 format: ')
            request_sms(full_number, message)
        elif available_choices == '2':
            file_name = input('Enter file name with phone numbers, one opted-in Indian number per line: ')
            multi_sms(file_name, message)
        else:
            print('Invalid choice.')

    except Exception as e:
        print(f'Invalid. Error: {e}')


if __name__ == "__main__":
    begin()
