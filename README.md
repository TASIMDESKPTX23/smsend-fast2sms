# SMSend Fast2SMS Notification Sender

This version sends consent-based SMS notifications through Fast2SMS.

## Setup

No external Python dependencies are required.

## Termux

Install Python and Git:

```bash
pkg update
pkg install python git
```

Clone your repo and enter the folder:

```bash
git clone YOUR_REPO_URL
cd YOUR_REPO_FOLDER
```

Set your Fast2SMS API key in the environment before running:

```bash
export FAST2SMS_API_KEY='YOUR_FAST2SMS_API_KEY'
```

Then start the tool:

```bash
python smsend.py
```

Or use the setup script:

```bash
chmod +x setup.sh
./setup.sh
```

## Phone Numbers

Fast2SMS expects Indian mobile numbers. Enter a 10-digit mobile number, or a `+91` number. For multiple recipients, put one opted-in number per line in `phones.txt`.

## Notes

- Do not hardcode API keys in this project.
- Only message people who have agreed to receive your messages.
- Rotate any API key that has been shared publicly or pasted into chat.
