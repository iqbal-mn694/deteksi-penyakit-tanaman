async function performDiagnosis() {
    const selected = Array.from(document.querySelectorAll('.symptom-checkbox:checked')).map(c => c.value);
    if (!selected.length) return alert("Pilih minimal satu gejala.");

    const res = await fetch('/api/diagnose', {
        method: 'POST',
        headers: {'Content-Type': 'application/json'},
        body: JSON.stringify({ symptoms: selected })
    });
    
    const result = await res.json();
    const emptyState = document.getElementById('state-empty');
    const resultState = document.getElementById('state-result');

    if (result.status === "success") {
        emptyState.classList.add('hidden');
        resultState.classList.remove('hidden');
        document.getElementById('res-name').innerText = result.data.name;
        document.getElementById('res-score').innerText = result.data.score.toFixed(0);
        document.getElementById('res-list').innerHTML = result.data.recommendations.map(r => `
            <li class="bg-slate-50 p-4 rounded-xl border border-slate-100 flex gap-3 italic">
                <i class="fas fa-check-circle text-emerald-500"></i> ${r}
            </li>`).join('');
    } else {
        alert(result.message);
    }
}