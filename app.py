from flask import Flask, request, Response, jsonify, render_template
import time
import random

app = Flask(__name__)


@app.route("/")
def home():
    return render_template("index.html")


# healthy endpoint
@app.route("/api")
def healthy():
    return "Service is healthy"


# hung service
@app.route("/sleep")
def sleep():
    while True:
        time.sleep(10)

# slow response
@app.route("/slow-service")
def slow_service():
    time.sleep(5)
    return jsonify({"message": "Slow service response"})


# slow streaming response
@app.route("/stream")
def stream():

    def generate():
        yield "<h2>Starting response...</h2>"
        time.sleep(2)

        yield "<p>Chunk 1</p>"
        time.sleep(2)

        yield "<p>Chunk 2</p>"
        time.sleep(2)

        yield "<p>Done</p>"

    return Response(generate(), content_type="text/html")


# random failure
@app.route("/flaky")
def flaky():
    if random.random() < 0.5:
        return jsonify({"error": "Random server failure"}), 500
    return jsonify({"message": "Success"})


# large CSV
@app.route("/large.csv")
def large_csv():

    def generate():
        yield "id,name,value\n"

        for i in range(20):
            time.sleep(0.3)
            yield f"{i},item{i},{i*10}\n"

    return Response(generate(), content_type="text/csv")


# slow upload
@app.route("/upload", methods=["POST"])
def upload():

    total = 0

    while True:
        chunk = request.stream.read(5)

        if not chunk:
            break

        total += len(chunk)

    return jsonify({"received_bytes": total})


# simulate memory pressure
memory_holder = []

@app.route("/oom")
def oom():

    mb = int(request.args.get("mb", "10"))

    try:
        memory_holder.append(bytearray(mb * 1024 * 1024))

        return jsonify({
            "status": "allocated",
            "memory_chunks": len(memory_holder)
        })

    except MemoryError:
        return jsonify({"error": "Out of memory"}), 500


@app.route("/clear-memory", methods=["POST"])
def clear_memory():
    memory_holder.clear()
    return jsonify({"status": "memory cleared"})


if __name__ == "__main__":
    app.run(debug=True)