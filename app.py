from flask import Flask, render_template, request
import pandas as pd
import joblib
import os
app = Flask(__name__)
artefacto = joblib.load("modelo_consumo_energia.pkl")
pipeline = artefacto["pipeline"]
columnas = artefacto["columnas"]
@app.route("/", methods=["GET", "POST"])
def index():
    prediccion = None
    error = None

    if request.method == "POST":
        try:
            datos = {
                "Lagging_Current_Reactive.Power_kVarh": float(request.form["Lagging_Current_Reactive.Power_kVarh"]),
                "Lagging_Current_Power_Factor": float(request.form["Lagging_Current_Power_Factor"]),
                "Leading_Current_Power_Factor": float(request.form["Leading_Current_Power_Factor"]),
                "NSM": int(request.form["NSM"]),
                "Leading_Current_Reactive_Power_kVarh": float(request.form["Leading_Current_Reactive_Power_kVarh"]),
                "Load_Type": request.form["Load_Type"]
            }

            entrada = pd.DataFrame([datos], columns=columnas)

            resultado = pipeline.predict(entrada)[0]
            prediccion = round(float(resultado), 4)

        except ValueError:
            error = "Verifica que los campos numéricos tengan valores válidos."
        except Exception as e:
            error = f"Ocurrió un error al generar la predicción: {str(e)}"

    return render_template("index.html", prediccion=prediccion, error=error)
if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=True)