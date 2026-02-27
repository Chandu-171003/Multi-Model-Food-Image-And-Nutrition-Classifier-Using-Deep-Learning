<h1 align="center">🍔 Multi-Model Food Image & Nutrition Classifier Using Deep Learning</h1>

<p align="center">
A Flask-based AI web application that classifies food images using 
<b>VGG16, ResNet50, and Custom CNN</b>, selects the best model prediction,
and provides detailed nutritional analysis with Redis caching support.
</p>

<hr>

<h2>📌 Project Overview</h2>

<p>
This project builds a complete Deep Learning pipeline that:
</p>

<ul>
<li>Classifies food images using 3 trained models</li>
<li>Selects the best prediction based on confidence</li>
<li>Fetches nutritional values (calories, protein, fat, vitamins, minerals)</li>
<li>Determines health status (Healthy / Moderate / Unhealthy)</li>
<li>Caches predictions using Redis for faster repeated inference</li>
</ul>

<hr>

<h2>🧠 Models Used</h2>

<ul>
<li>Custom CNN Model</li>
<li>VGG16 Model</li>
<li>ResNet50 Model</li>
</ul>

Model loading & prediction logic: <br>
<code>utils.py</code> :contentReference[oaicite:0]{index=0}

Model storage into Redis: <br>
<code>models.py</code> :contentReference[oaicite:1]{index=1}

<hr>

<h2>🍱 Supported Food Classes</h2>

<p>
34 Food Categories including:
Biryani, Burger, Pizza, Samosa, Idli, Dhokla, Masala Dosa, Pav Bhaji, Sushi, Taco, etc.
</p>

Class mapping file: <br>
<code>custom_cnn_class_indices.json</code> :contentReference[oaicite:2]{index=2}

<hr>

<h2>🥗 Nutrition Dataset</h2>

Each food item contains:
<ul>
<li>Calories</li>
<li>Protein (g)</li>
<li>Carbohydrates (g)</li>
<li>Fat (g)</li>
<li>Fiber (g)</li>
<li>Vitamins</li>
<li>Minerals</li>
</ul>

Nutrition JSON File: <br>
<code>food_nutrition_data.json</code> :contentReference[oaicite:3]{index=3}

Redis nutrition upload script: <br>
<code>nutrients.py</code> :contentReference[oaicite:4]{index=4}

<hr>

<h2>⚙️ System Architecture</h2>

<ol>
<li>User uploads image via Flask UI</li>
<li>Image stored in <code>static/uploads</code></li>
<li>Image hash generated</li>
<li>Redis checked for cached prediction</li>
<li>If not cached → All 3 models predict</li>
<li>Best confidence selected</li>
<li>Nutrition fetched</li>
<li>Health classification applied</li>
<li>Result stored in Redis</li>
<li>Output rendered in UI</li>
</ol>

Main Flask App: <br>
<code>app.py</code> :contentReference[oaicite:5]{index=5}

<hr>

<h2>📂 Dataset Preparation</h2>

Dataset splitting logic:
<code>data_split.py</code> :contentReference[oaicite:6]{index=6}

Data validation check:
<code>check.py</code> :contentReference[oaicite:7]{index=7}

Dataset Structure:
<pre>
Splitted_dataset/
 ├── training_data/
 ├── validation_data/
 └── testing_data/
</pre>

<hr>

<h2>🚀 Installation Guide</h2>

<h3>1️⃣ Clone Repository</h3>

<pre>
git clone https://github.com/yourusername/food-classifier.git
cd food-classifier
</pre>

<h3>2️⃣ Create Virtual Environment</h3>

<pre>
python -m venv venv
venv\Scripts\activate
</pre>

<h3>3️⃣ Install Requirements</h3>

<pre>
pip install -r requirements.txt
</pre>

Requirements file: <br>
<code>requirements.txt</code> :contentReference[oaicite:8]{index=8}

<h3>4️⃣ Start Redis Server</h3>

<pre>
redis-server
</pre>

<h3>5️⃣ Store Models in Redis</h3>

<pre>
python models.py
</pre>

<h3>6️⃣ Store Nutrition Data in Redis</h3>

<pre>
python nutrients.py
</pre>

<h3>7️⃣ Run Application</h3>

<pre>
python app.py
</pre>

Open in browser:
<pre>
http://127.0.0.1:5000/
</pre>

<hr>

<h2>📊 Health Classification Logic</h2>

<ul>
<li>Calories ≤ 250 & Fat ≤ 10g & Fiber ≥ 3g → Healthy</li>
<li>Calories > 300 or Fat > 15g → Unhealthy</li>
<li>Else → Moderate</li>
</ul>

Implemented in: <br>
<code>utils.py</code> :contentReference[oaicite:9]{index=9}

<hr>

<h2>📈 Logging System</h2>

Logging utility file: <br>
<code>log_code.py</code> :contentReference[oaicite:10]{index=10}

Redis connection test:
<code>main.py</code> :contentReference[oaicite:11]{index=11}

<hr>

<h2>🖼 Features</h2>

✔ Multi-model prediction  
✔ Best confidence selection  
✔ Nutrition estimation  
✔ Health categorization  
✔ Redis caching  
✔ Flask web interface  
✔ Model storage in Redis  
✔ Base64 encoding for safe model storage  

<hr>

<h2>📌 Future Enhancements</h2>

<ul>
<li>Calorie recommendation based on BMI</li>
<li>User login & history tracking</li>
<li>Cloud deployment (AWS / GCP)</li>
<li>Mobile app integration</li>
<li>Real-time food detection via camera</li>
</ul>

<hr>

<h2>👨‍💻 Author</h2>

<p>
<b>M. Chandra Kanth</b><br/>
Data Science Intern<br/>
The Skill Union | Vihara Tech | 
Contact Mail : mck42945@gmail.com
</p>

<hr>

<h3 align="center">⭐ If you like this project, don't forget to star the repository!</h3>
