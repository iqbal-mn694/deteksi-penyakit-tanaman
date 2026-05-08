document.addEventListener('DOMContentLoaded', function() {
  const container = document.getElementById('cy');
  if (!container) return;

  // Data passed from HTML via data-attribute or global variable
  const graphData = JSON.parse(container.getAttribute('data-graph'));

  const cy = cytoscape({
    container: container,
    elements: [...graphData.nodes, ...graphData.edges],
    style: [
      {
        selector: 'node',
        style: {
          'label': 'data(label)',
          'text-valign': 'center',
          'text-halign': 'center',
          'color': '#fff',
          'font-size': '10px',
          'font-weight': 'bold',
          'width': '80px',
          'height': '80px',
          'background-color': '#475569',
          'text-wrap': 'wrap',
          'text-max-width': '60px'
        }
      },
      {
        selector: 'node[type="disease"]',
        style: { 'background-color': '#059669', 'width': '100px', 'height': '100px' }
      },
      {
        selector: 'node[type="symptom"]',
        style: { 'background-color': '#f59e0b' }
      },
      {
        selector: 'node[type="recommendation"]',
        style: { 'background-color': '#0ea5e9' }
      },
      {
        selector: 'edge',
        style: {
          'width': 2,
          'line-color': '#cbd5e1',
          'target-arrow-shape': 'triangle',
          'curve-style': 'bezier',
          'label': 'data(label)',
          'font-size': '8px',
          'color': '#94a3b8'
        }
      }
    ],
    
    layout: { name: 'cose', animate: true, padding: 50 }
    });
});