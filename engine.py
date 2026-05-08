from owlready2 import *

class SemanticEngine:
  def __init__(self, ontology_path):
    try:
      self.onto = get_ontology(ontology_path).load()
    except Exception as e:
      raise Exception(f"Failed to initialize ontology: {e}")

  def get_symptoms_list(self):
    return [s.name.replace("_", " ") for s in self.onto.Gejala.instances()]

  def infer_disease(self, selected_symptoms):
    results = []
    user_input_set = set(selected_symptoms)

    for disease in self.onto.Penyakit.instances():
      graph_symptoms = [s.name.replace("_", " ") for s in disease.memiliki_gejala]
      matched = list(user_input_set.intersection(graph_symptoms))

      if matched:
        recommendations = [r.name.replace("_", " ") for r in disease.memiliki_saran]
        results.append({
          "name": disease.name.replace("_", " "),
          "score": (len(matched) / len(graph_symptoms)) * 100,
          "matched_symptoms": matched,
            "recommendations": recommendations if recommendations else ["Konsultasi dengan ahli."]
        })

      return sorted(results, key=lambda x: x['score'], reverse=True)

  def get_graph_data(self):
    nodes, edges, cache = [], [], set()

    for disease in self.onto.Penyakit.instances():
      d_id = str(disease.name)
      self._add_node(nodes, cache, d_id, "disease")

      for symptom in disease.memiliki_gejala:
        s_id = str(symptom.name)
        self._add_node(nodes, cache, s_id, "symptom")
        edges.append({"data": {"source": d_id, "target": s_id, "label": "gejala"}})

        for rec in disease.memiliki_saran:
          r_id = str(rec.name)
          self._add_node(nodes, cache, r_id, "recommendation")
          edges.append({"data": {"source": d_id, "target": r_id, "label": "saran"}})
    return {"nodes": nodes, "edges": edges}

  def _add_node(self, nodes, cache, node_id, node_type):
    if node_id not in cache:
      nodes.append({
        "data": {"id": node_id, "label": node_id.replace("_", " "), "type": node_type}
      })
    cache.add(node_id)