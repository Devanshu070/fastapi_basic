# FastAPI Basic - ML Model Deployment 🚀

This project showcases a learning journey with FastAPI — starting from basic routes and evolving into deploying a machine learning model with a backend API and CLI-based frontend.

---

## 📘 Learning Flow

1. **Understanding Basics:**
   - `1.main.py` and `2.main1.py` contain basic FastAPI examples to learn:
     - Route creation (`@app.get`, `@app.post`)
     - Path and query parameters
     - Pydantic models for data validation

2. **Building a Real Project:**
   - Used the **insurance dataset** to train a regression model
   - Saved the trained model (`model.pkl`) using `pickle`
   - Created a FastAPI backend (`app.py`) to serve predictions via REST API
   - Built a Python frontend (`frontend.py`) that lets users interact with the API via the terminal

---

## 🗂️ Project Structure

```
fastapi_basic/
├── app.py                  # FastAPI backend server with /predict endpoint
├── frontend.py             # CLI frontend using requests
├── fastapi_ml_model.ipynb  # Jupyter notebook for training the ML model
├── model.pkl               # Trained scikit-learn model
├── insurance.csv           # Dataset used for model training
├── patients.json           # Sample input records for testing
├── 1.main.py               # FastAPI hello world + path param example
├── 2.main1.py              # Basic POST endpoint with Pydantic model
├── .gitignore
└── README.md
```

---

## ⚙️ Installation Instructions

### 1. Clone the Repository

```bash
git clone https://github.com/Devanshu070/fastapi_basic.git
cd fastapi_basic
```

### 2. Create and Activate Virtual Environment

```bash
python3 -m venv myenv
source myenv/bin/activate        # For Mac/Linux
# OR
myenv\Scripts\activate           # For Windows
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

> If `requirements.txt` isn't available, install manually:
```bash
pip install fastapi uvicorn scikit-learn pandas requests
```

---

## 🚀 Running the Backend API

```bash
uvicorn app:app --reload
```

Then open your browser and go to:
👉 [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)

Use the Swagger UI to test the `/predict` endpoint.

---

## 🧠 How the Prediction Works

- The model was trained using `insurance.csv` to predict **insurance charges**
- Features used:
  - `age`, `sex`, `bmi`, `children`, `smoker`, `region`
- The trained model is saved as `model.pkl`
- FastAPI loads this model and predicts charges from incoming JSON input

---

### 🔁 Sample API Input (POST `/predict`)

```json
{
  "age": 30,
  "sex": "male",
  "bmi": 27.5,
  "children": 2,
  "smoker": "no",
  "region": "southeast"
}
```

---

## 💻 Running the Frontend (Terminal UI)

You can also use the simple CLI to interact with the API:

```bash
python frontend.py
```

It sends requests to the FastAPI server and prints predictions.

---

## 📓 Notebook Training Pipeline

- The file `fastapi_ml_model.ipynb` contains the full training pipeline:
  - Loads `insurance.csv`
  - Encodes categorical features
  - Trains a linear regression model
  - Saves the model using `pickle`

---

## ✅ Example Flow

1. Start the backend:
   ```bash
   uvicorn app:app --reload
   ```

2. In another terminal, run:
   ```bash
   python frontend.py
   ```

3. Enter user details and see the predicted insurance charges!

---

## 🧾 License

This project is open-source and available under the [MIT License](LICENSE).

---

## 🙋‍♂️ Author

**Devanshu Gupta**  
GitHub: [@Devanshu070](https://github.com/Devanshu070)

---

## ✨ Contributions

Pull requests and issues are welcome! Feel free to fork and improve the project.