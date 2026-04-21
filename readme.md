# WhatsApp Automation Bot
This is whatsapp automation bot using python and selenium. It can send messages to a list of contacts or groups.

## Installation

1. Clone the repository

````bash
git clone
```2. Install the required packages
```bash
pip install selenium pandas
```3. Run the bot
```bash
python bot.py
````
## Usage

1. The bot will open WhatsApp Web in your default browser. Scan the QR code to log in.
2. The bot will read the contacts and messages from the `contacts.csv` file. The
   file should have the following format:

````name,phone,message
John Doe,+1234567890,Hello John!
Jane Doe,+0987654321,Hello Jane!
````
3. The bot will send the specified message to each contact in the list.
## Note
- Make sure to have the latest version of Chrome and the corresponding ChromeDriver installed.
- The bot may not work if WhatsApp Web changes its interface. In that case, you may need to update the selectors in the `bot.py` file.
- Use this bot responsibly and do not spam contacts.
## License
This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details
## Author
 - Mohammad Ullah