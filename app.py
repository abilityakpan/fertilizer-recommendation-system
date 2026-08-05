import os
import joblib
import pandas as pd
import numpy as np
import mysql.connector
from flask import Flask, render_template, request, redirect, url_for, flash, jsonify
from dotenv import load_dotenv
import os
from agent.agronomy_agent import AgronomyAgentEngine
from agent.agronomy_agent import AgronomyAgentEngine


load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")

# Load environment variables before initializing the agent
load_dotenv()

app = Flask(__name__)
app.secret_key = 'fertilizer_secret_key'






# -------------------------------------------------------------
# 1. Initialize AI Agent Engine & Load Pre-trained ML Artifacts
# -------------------------------------------------------------
agent_engine = AgronomyAgentEngine()

MODEL_PATH = os.path.join('models', 'fertilizer_pipeline.pkl')
ENCODER_PATH = os.path.join('models', 'target_encoder.pkl')

pipeline = joblib.load(MODEL_PATH)
target_encoder = joblib.load(ENCODER_PATH)

# -------------------------------------------------------------
# 2. Database Connection Helper
# -------------------------------------------------------------
def get_db_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",          # Default XAMPP username
        password="",          # Default XAMPP password is empty
        database="fertilizer_db"
    )

# -------------------------------------------------------------
# 3. Routes & Controller Logic
# -------------------------------------------------------------
@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        try:
            # Extract Numerical Inputs from Form
            soil_ph = float(request.form['soil_ph'])
            soil_moisture = float(request.form['soil_moisture'])
            organic_carbon = float(request.form['organic_carbon'])
            electrical_conductivity = float(request.form['electrical_conductivity'])
            nitrogen_level = float(request.form['nitrogen_level'])
            phosphorus_level = float(request.form['phosphorus_level'])
            potassium_level = float(request.form['potassium_level'])
            temperature = float(request.form['temperature'])
            humidity = float(request.form['humidity'])
            rainfall = float(request.form['rainfall'])
            yield_last_season = float(request.form['yield_last_season'])

            # Extract Categorical Inputs from Form
            soil_type = request.form['soil_type']
            crop_type = request.form['crop_type']
            crop_growth_stage = request.form['crop_growth_stage']
            season = request.form['season']
            irrigation_type = request.form['irrigation_type']
            previous_crop = request.form['previous_crop']
            region = request.form['region']
            fertilizer_used_last_season = request.form['fertilizer_used_last_season']

            # ---------------------------------------------------------
            # Calculate Derived/Engineered Features
            # ---------------------------------------------------------
            eps = 1e-5
            n_p_ratio = nitrogen_level / (phosphorus_level + eps)
            n_k_ratio = nitrogen_level / (potassium_level + eps)
            p_k_ratio = phosphorus_level / (potassium_level + eps)
            leaching_risk_index = rainfall / (soil_ph + eps)

            # Create Pandas DataFrame for Prediction Batch
            input_data = pd.DataFrame([{
                'Soil_pH': soil_ph,
                'Soil_Moisture': soil_moisture,
                'Organic_Carbon': organic_carbon,
                'Electrical_Conductivity': electrical_conductivity,
                'Nitrogen_Level': nitrogen_level,
                'Phosphorus_Level': phosphorus_level,
                'Potassium_Level': potassium_level,
                'Temperature': temperature,
                'Humidity': humidity,
                'Rainfall': rainfall,
                'Yield_Last_Season': yield_last_season,
                'N_P_Ratio': n_p_ratio,
                'N_K_Ratio': n_k_ratio,
                'P_K_Ratio': p_k_ratio,
                'Leaching_Risk_Index': leaching_risk_index,
                'Soil_Type': soil_type,
                'Crop_Type': crop_type,
                'Crop_Growth_Stage': crop_growth_stage,
                'Season': season,
                'Irrigation_Type': irrigation_type,
                'Previous_Crop': previous_crop,
                'Region': region,
                'Fertilizer_Used_Last_Season': fertilizer_used_last_season
            }])

            # Make Prediction
            pred_encoded = pipeline.predict(input_data)[0]
            recommended_fertilizer = target_encoder.inverse_transform([pred_encoded])[0]

            # ---------------------------------------------------------
            # Log Prediction Result into MySQL Database
            # ---------------------------------------------------------
            conn = get_db_connection()
            cursor = conn.cursor()
            query = """
                INSERT INTO predictions 
                (region, soil_type, crop_type, crop_growth_stage, nitrogen_level, phosphorus_level, potassium_level, soil_ph, rainfall, recommended_fertilizer)
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
            """
            cursor.execute(query, (
                region, soil_type, crop_type, crop_growth_stage,
                nitrogen_level, phosphorus_level, potassium_level,
                soil_ph, rainfall, recommended_fertilizer
            ))
            conn.commit()
            cursor.close()
            conn.close()

            return render_template('index.html', recommendation=recommended_fertilizer, form_data=request.form)

        except Exception as e:
            flash(f"Error during prediction: {str(e)}", "danger")
            return redirect(url_for('index'))

    return render_template('index.html', recommendation=None)


@app.route('/history')
def history():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM predictions ORDER BY created_at DESC LIMIT 50")
    records = cursor.fetchall()
    cursor.close()
    conn.close()
    return render_template('history.html', records=records)

# -------------------------------------------------------------
# 4. AI Agent API Route
# -------------------------------------------------------------
@app.route('/api/agent/chat', methods=['POST'])
def agent_chat():
    data = request.get_json() or {}
    user_message = data.get('message', '')
    context = data.get('context', {})

    if not user_message:
        return jsonify({'error': 'Message parameter is required.'}), 400

    try:
        agent_response = agent_engine.run_query(query=user_message, context=context)
        return jsonify({'response': agent_response})
    except Exception as e:
        return jsonify({'error': f"Agent processing failed: {str(e)}"}), 500


if __name__ == '__main__':
    app.run(debug=True, port=5000)