import os
from flask import Flask, render_template, request, jsonify
from engine import SemanticEngine

app = Flask(__name__)
ONTOLOGY_FILE = os.path.join("data", "mendong_disease.owl")
engine = SemanticEngine(ONTOLOGY_FILE)


@app.route('/')
def index():
  return render_template('index.html', symptoms=engine.get_symptoms_list())


@app.route('/basis-pengetahuan')
def knowledge_base():
  return render_template('knowledge.html', graph_data=engine.get_graph_data())

@app.route('/api/diagnose', methods=['POST'])
def api_diagnose():
  user_symptoms = request.json.get('symptoms', [])
  if not user_symptoms:
    return jsonify({
      "status": "error",
      "message": "Gejala tidak terpilih."
    })

  inference = engine.infer_disease(user_symptoms)
  return jsonify({"status": "success", "data": inference[0]}) if inference else \
    jsonify({"status": "empty", "message": "Penyakit tidak ditemukan."})

if __name__ == '__main__':
    app.run(debug=True)
