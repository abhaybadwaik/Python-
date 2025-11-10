from datetime import date

# Creating a date object
today = date(2024, 12, 31)  # Year, Month, Day
print(today)  # Output: 2024-12-31

from datetime import time

# Creating a time object
time_obj = time(14, 30, 45)  # Hour, Minute, Second
print(time_obj)  # Output: 14:30:45

from datetime import datetime

# Creating a datetime object
result = datetime(2025,1,2,12,31,23)

from datetime import date

# Get today's date
today = date.today()
print(today)  # Output: 2024-12-31 (current date)


# STRING FORMATTING
from datetime import datetime

# Current date and time
now = datetime.now()

# Format the current date and time
formatted = now.strftime("%Y-%m-%d %H:%M:%S")
print(now)  # Output: 2024-12-31 14:30:45


from datetime import datetime

now = datetime.now()

# Example: Display the full date and weekday
formatted = now.strftime("%A, %B %d, %Y")
print(formatted)  # Output: Tuesday, December 31, 2024

from datetime import datetime

# Example: Parsing a string into a datetime object
date_str = "2024-12-31 14:30:45"
dt_obj = datetime.strptime(date_str, "%Y-%m-%d %H:%M:%S")
print(dt_obj)  # Output: 2024-12-31 14:30:45















