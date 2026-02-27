from flask import Flask, render_template, request
import os
import redis
import json
import hashlib
from utils import predict_best_model, class_labels, vgg_model, resnet_model, cnn_model

app = Flask(__name__)

UPLOAD_FOLDER = "static/uploads"
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

# ---------------------------
# Connect to Redis
# ---------------------------
r = redis.Redis(host="localhost", port=6379, db=0, decode_responses=True)


@app.route("/", methods=["GET", "POST"])
def index():

    if request.method == "POST":

        file = request.files.get("file")

        if file and file.filename != "":

            file_path = os.path.join(app.config["UPLOAD_FOLDER"], file.filename)
            file.save(file_path)

            # Create Unique Hash Key (Better than filename)
            with open(file_path, "rb") as f:
                file_hash = hashlib.md5(f.read()).hexdigest()

            cache_key = f"prediction:{file_hash}"

            #  CHECK REDIS FIRST
            cached_data = r.get(cache_key)

            if cached_data:
                print("Returning Cached Result")
                cached_result = json.loads(cached_data)

                return render_template("index.html",
                                       image=file.filename,
                                       results=cached_result["results"],
                                       best_model=cached_result["best_model"],
                                       best_class=cached_result["best_class"],
                                       best_conf=cached_result["best_conf"],
                                       nutrition=cached_result["nutrition"],
                                       health_status=cached_result["health_status"],
                                       classes=class_labels.values())


            results, best_model, best_class, best_conf, nutrition, health_status = predict_best_model(file_path)


            cache_data = {
                "results": results,
                "best_model": best_model,
                "best_class": best_class,
                "best_conf": round(best_conf, 2),
                "nutrition": nutrition,
                "health_status": health_status
            }

            r.set(cache_key, json.dumps(cache_data))

            print("Stored in Redis")

            return render_template("index.html",
                                   image=file.filename,
                                   results=results,
                                   best_model=best_model,
                                   best_class=best_class,
                                   best_conf=round(best_conf, 2),
                                   nutrition=nutrition,
                                   health_status=health_status,
                                   classes=class_labels.values())

    return render_template("index.html", classes=class_labels.values())


if __name__ == "__main__":
    app.run(debug=True)