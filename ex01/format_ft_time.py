import time, datetime

today = datetime.date.today()
print(f"Seconds since January 1, 1970: {time.time()} or {time.time():.2e} in sientific notation\n{today.strftime('%b %d %Y')}")