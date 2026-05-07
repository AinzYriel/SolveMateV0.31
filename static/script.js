lucide.createIcons();
let currentFormula = null;

function toggleTheme() {
    const html = document.documentElement;
    const icon = document.getElementById('theme-icon');
    if (html.getAttribute('data-theme') === 'light') {
        html.setAttribute('data-theme', 'dark');
        icon.setAttribute('data-lucide', 'sun');
    } else {
        html.setAttribute('data-theme', 'light');
        icon.setAttribute('data-lucide', 'moon');
    }
    lucide.createIcons();
}

function formatNumber(num) {
    if (Math.abs(num) < 0.001 || Math.abs(num) > 10000) {
        return num.toExponential(3);
    }
    return num.toFixed(4);
}

function filterCategory(cat) {
    document.querySelectorAll('.nav-item').forEach(el => el.classList.remove('active'));
    event.currentTarget.classList.add('active');

    document.querySelectorAll('.category-sec').forEach(sec => {
        sec.style.display = (cat === 'all' || sec.dataset.category === cat) ? 'block' : 'none';
    });
}

function handleSearch() {
    const q = document.getElementById('formulaSearch').value.toLowerCase();
    document.querySelectorAll('.card').forEach(card => {
        const title = card.dataset.title.toLowerCase();
        const eq = card.querySelector('.card-eqn').textContent.toLowerCase();
        const match = title.includes(q) || eq.includes(q);
        card.style.display = match ? 'flex' : 'none';
    });
}

function openSolver(id) {
    fetch(`/api/formula/${id}`).then(r => r.json()).then(f => {
        currentFormula = f;
        document.getElementById('m-title').innerText = f.title;
        const container = document.getElementById('m-inputs');
        container.innerHTML = f.vars.map(v => `
            <div class="input-group">
                <label style="font-size: 0.8rem; font-weight: 600;">${v.label} (${v.symbol})</label>
                <div class="input-row">
                    <input type="number" id="v_${v.name}" placeholder="Value" step="any">
                    <select id="u_${v.name}">
                        ${v.units.map(unit => `<option value="${unit}">${unit}</option>`).join('')}
                    </select>
                </div>
            </div>
        `).join('');

        document.getElementById('solution-area').style.display = 'none';
        document.getElementById('solverModal').style.display = 'flex';
        validateForm();
        lucide.createIcons(); // Refresh icons
    });
}

function closeModal() {
    document.getElementById('solverModal').style.display = 'none';
}

function validateForm() {
    const inputs = Array.from(document.querySelectorAll('#m-inputs input'));
    const empty = inputs.filter(i => i.value === "");
    const btn = document.getElementById('m-calc-btn');
    btn.disabled = empty.length !== 1;
    if(empty.length === 1) {
        const targetLabel = empty[0].parentElement.parentElement.querySelector('label').textContent;
        btn.innerText = `Solve for ${targetLabel}`;
    } else {
        btn.innerText = "Fill all but one field";
    }
}

function performCalculation() {
    const payload = { fid: currentFormula.id, vals: {}, units: {} };
    currentFormula.vars.forEach(v => {
        payload.vals[v.name] = document.getElementById(`v_${v.name}`).value;
        payload.units[v.name] = document.getElementById(`u_${v.name}`).value;
    });

    fetch('/api/calculate', {
        method: 'POST',
        headers: {'Content-Type': 'application/json'},
        body: JSON.stringify(payload)
    })
    .then(r => r.json())
    .then(data => {
        const area = document.getElementById('solution-area');
        area.style.display = 'block';

        document.getElementById('steps-container').innerHTML = data.steps.map(s => `<div class="step">${s}</div>`).join('');

        if (data.error) {
            document.getElementById('final-res').innerHTML = `<span style="color: #ef4444;">Error: ${data.error}</span>`;
        } else {
            document.getElementById('final-res').innerHTML = `💡 Result: <strong>${formatNumber(data.res)} ${data.unit}</strong>`;
        }
    }).catch(err => {
        console.error('Calc error:', err);
        document.getElementById('final-res').innerHTML = `<span style="color: #ef4444;">Network error</span>`;
    });
}

// Close modal on outside click
document.getElementById('solverModal').addEventListener('click', function(e) {
    if (e.target === this) closeModal();
});