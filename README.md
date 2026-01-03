# Titanic Survival Prediction

End-to-end Titanic survival prediction project with a Django REST-style backend, an HTML/CSS/JS frontend, and a separately trained ML model.

## ML models used and why

- **Logistic Regression**: A simple, interpretable linear classifier that outputs survival probabilities. It works well as a **baseline** on tabular, binary classification problems like Titanic because it handles numeric and one-hot encoded categorical features cleanly and gives coefficients you can inspect (e.g., how being female or in 1st class affects survival odds).
- **Random Forest Classifier**: An ensemble of decision trees that captures **non‑linear relationships** and feature interactions (e.g., combinations of `Pclass`, `Sex`, `Age`, and family size). It is usually more accurate than a single linear model, is robust to outliers and noisy features, and naturally handles mixed feature scales, which makes it a strong choice for structured datasets like Titanic.

In the notebook, both models are trained and evaluated; then the better‑performing one (typically the Random Forest) is saved and deployed as `model.pkl` for the backend API.

## Project Structure

```text
titanic_survival_project/
├── backend/
│   ├── titanic/
│   │   ├── settings.py
│   │   ├── urls.py
│   │   ├── wsgi.py
│   ├── predictor/
│   │   ├── views.py
│   │   ├── urls.py
│   │   ├── ml/
│   │   │   ├── model.pkl        # copied from ml_model/model.pkl after training
│   │   │   ├── preprocess.py
│   ├── manage.py
│
├── ml_model/
│   ├── train_model.ipynb        # trains and saves model.pkl
│   ├── titanic_train.csv        # download from Kaggle (not included)
│   ├── titanic_test.csv         # download from Kaggle (not included)
│   ├── model.pkl                # trained model bundle (model + scaler + feature_cols)
│   ├── requirements.txt
│
├── frontend/
│   ├── index.html
│   ├── style.css
│   ├── script.js
```

## 1. Set up and train the model

1. Create and activate a virtual environment in the `ml_model` folder.
2. Install dependencies:

   ```bash
   pip install -r ml_model/requirements.txt
   ```

3. Download the Titanic dataset from Kaggle and place the files as:

   - `ml_model/titanic_train.csv`
   - `ml_model/titanic_test.csv`

4. Open `ml_model/train_model.ipynb` in Jupyter / VS Code, run all cells to:

   - load and preprocess data,
   - train baseline models,
   - save the best-performing model bundle to `ml_model/model.pkl`.

5. Copy the trained model bundle to the backend app so the API can load it:

   ```bash
   copy ml_model\model.pkl backend\predictor\ml\model.pkl
   ```

## 2. Run the Django backend

1. From the `backend` folder, install Django into your (backend) virtual environment:

   ```bash
   pip install django joblib scikit-learn
   ```

2. Apply migrations and start the development server:

   ```bash
   cd backend
   python manage.py migrate
   python manage.py runserver
   ```

3. The prediction endpoint will be available at:

   - `http://127.0.0.1:8000/predict/` (expects POST JSON)

Example JSON body:

```json
{
  "pclass": 3,
  "sex": "female",
  "age": 25,
  "sibsp": 0,
  "parch": 0,
  "fare": 7.25,
  "embarked": "S"
}
```

## 3. Frontend

Open `frontend/index.html` in a browser (or serve it via a simple static server). The form submits a POST request to `/predict/` and displays survival prediction and probability.

If the frontend is deployed separately from the backend (e.g., Vercel for frontend and Render for backend), update the fetch URL in `frontend/script.js` to point to the deployed backend URL, for example:

```js
const response = await fetch('https://your-backend.onrender.com/predict/', { ... })
```

## 4. Deployment (high-level)

- **Backend (Django)**: Deploy to a service like Render or Railway. Make sure to:
  - set `DEBUG = False` and configure `ALLOWED_HOSTS`,
  - collect static files,
  - provide the `model.pkl` file in the container/image.

- **Frontend (static)**: Deploy `frontend/` to Vercel, Netlify or any static host and point the JS `fetch` URL to the backend API.

This repository now matches the high-level architecture you described and can be customized further (better models, richer UI, authentication, etc.).
