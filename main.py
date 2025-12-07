import time

print("MyBOT is now running 24/7 from GitHub!")

while True:
    now = time.strftime("%Y-%m-%d %H:%M:%S")
    print(f"Alive → {now}")
    with open("log.txt", "a") as f:
        f.write(f"Running at {now}\n")
    time.sleep(300)  # every 5 minutes