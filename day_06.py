#daily journal logger

import datetime

entry = input("What did you learned today? ").strip()
rating = input("Rate your productivity today (1-5, optional)").strip()

now = datetime.datetime.now()
date_str = now.strftime("%Y-%m-%d - %I:%M %p")

journal_entry = f"\n {date_str}\n {entry}"
if rating:
  journal_entry += f"\n Productivity rating: {rating}"
journal_entry += '\n' + '-' * 50

with open("learning_journal.txt", "a", encoding="utf-8") as f:
  f.write(journal_entry)

print(f"\n Your journal entry has been saved")
