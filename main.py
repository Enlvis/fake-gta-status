from pypresence import Presence
import time

CLIENT_ID = "1541457549218545715"

rpc = Presence(CLIENT_ID)
rpc.connect()

statuses = [
    ("Gra w GTA VI", "Los Santos"),
    ("Zwiedzanie Los Santos", "Vice City"),
    ("Jadę samochodem", "Los Santos"),
    ("Wykonuje misję", "Vice City"),
]

try:
    while True:
        for details, state in statuses:
            rpc.update(
                details=details,
                state=state,
                large_image="logo",
                large_text="Grand Theft Auto VI",
                start=int(time.time())
            )

            print(f"Status: {details} {state}")

            time.sleep(120)

except KeyboardInterrupt:
    rpc.clear()
    rpc.close()
