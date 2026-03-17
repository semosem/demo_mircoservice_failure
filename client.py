import requests
import time
import sys

BASE = "http://127.0.0.1:5000"

session = requests.Session()


def slow_data():

    for part in [b"hello", b" ", b"world"]:
        print("sending:", part)
        yield part
        time.sleep(3)


def run(path):

    try:
        r = session.get(BASE + "/" + path, timeout=5)

        print(r)
        print(r.text)

    except requests.exceptions.ReadTimeout:
        print("Timeout occurred")

    except requests.exceptions.ConnectionError:
        print("Connection error")


def upload():

    r = session.post(BASE + "/upload", data=slow_data())

    print(r)
    print(r.text)


if __name__ == "__main__":

    cmd = sys.argv[1] if len(sys.argv) > 1 else ""

    if cmd == "sleep":
        run("sleep")

    elif cmd == "stream":
        run("stream")

    elif cmd == "flaky":
        run("flaky")

    elif cmd == "csv":
        run("large.csv")

    elif cmd == "upload":
        upload()

    elif cmd == "oom":
        run("oom?mb=50")

    else:
        run("api")