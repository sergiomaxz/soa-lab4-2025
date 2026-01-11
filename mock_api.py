from flask import Flask, request, jsonify

app = Flask(__name__)
rides_db = {}

@app.route('/create', methods=['POST'])
def create_ride():
    data = request.json
    ride_id = data.get('ride_id')
    rides_db[ride_id] = {"status": "Created", "data": data}
    print(f"✅ [API] Ride {ride_id} CREATED")
    return jsonify({"status": "Created", "ride_id": ride_id})

@app.route('/finish', methods=['POST'])
def finish_ride():
    data = request.json
    ride_id = data.get('ride_id')
    print(f"🏁 [API] Ride {ride_id} FINISHED")
    return jsonify({"status": "Accepted", "saga": "Pending"})

if __name__ == '__main__':
    app.run(port=5000)