document.addEventListener('DOMContentLoaded', () => {
    fetchStats();

    const form = document.getElementById('predictionForm');
    if (form) {
        form.addEventListener('submit', handleFormSubmit);
    }
});

async function handleFormSubmit(e) {
    e.preventDefault();

    const btn = document.getElementById('predictBtn');
    const originalContent = btn.innerHTML;
    btn.innerHTML = '<i class="fa-solid fa-spinner fa-spin"></i> Analyzing...';
    btn.disabled = true;

    const formData = new FormData(e.target);
    const data = Object.fromEntries(formData.entries());

    // Convert string values to numbers
    for (let key in data) {
        if (key !== 'patient_name') { // Skip non-numeric fields
            data[key] = Number(data[key]);
        }
    }

    try {
        const response = await fetch('/api/predict/', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
                'X-CSRFToken': getCookie('csrftoken')
            },
            body: JSON.stringify(data)
        });

        const result = await response.json();

        if (response.ok) {
            showResult(result);
            fetchStats(); // Update stats after successful prediction
        } else {
            alert('Error: ' + JSON.stringify(result));
        }
    } catch (error) {
        console.error('Error:', error);
        alert('An error occurred while processing your request.');
    } finally {
        btn.innerHTML = originalContent;
        btn.disabled = false;
    }
}

function showResult(data) {
    const placeholder = document.getElementById('resultPlaceholder');
    const content = document.getElementById('resultContent');
    const badge = document.getElementById('predictionBadge');
    const bar = document.getElementById('probabilityBar');
    const probText = document.getElementById('probabilityText');

    if (placeholder) placeholder.classList.add('hidden');
    if (content) content.classList.remove('hidden');

    const isDisease = data.prediction === 1;
    const probability = (data.probability * 100).toFixed(1);

    if (isDisease) {
        if (badge) {
            badge.className = 'prediction-badge badge-danger';
            badge.innerHTML = '<i class="fa-solid fa-triangle-exclamation"></i> <span>High Risk Detected</span>';
        }
        if (bar) bar.style.backgroundColor = 'var(--danger)';
    } else {
        if (badge) {
            badge.className = 'prediction-badge badge-success';
            badge.innerHTML = '<i class="fa-solid fa-circle-check"></i> <span>Low Risk Assessment</span>';
        }
        if (bar) bar.style.backgroundColor = 'var(--success)';
    }

    // Animate progress bar
    setTimeout(() => {
        if (bar) bar.style.width = `${probability}%`;
    }, 100);

    if (probText) probText.innerText = `${probability}%`;
}

async function fetchStats() {
    try {
        const response = await fetch('/api/stats/');
        const data = await response.json();

        if (response.ok) {
            if (document.getElementById('statTotal')) document.getElementById('statTotal').innerText = data.total;
            if (document.getElementById('statHighRisk')) document.getElementById('statHighRisk').innerText = data.high_risk;
            if (document.getElementById('statPositive')) document.getElementById('statPositive').innerText = data.positive;
            if (document.getElementById('statNegative')) document.getElementById('statNegative').innerText = data.negative;
        }
    } catch (error) {
        console.error('Error fetching stats:', error);
    }
}

function getCookie(name) {
    let cookieValue = null;
    if (document.cookie && document.cookie !== '') {
        const cookies = document.cookie.split(';');
        for (let i = 0; i < cookies.length; i++) {
            const cookie = cookies[i].trim();
            if (cookie.substring(0, name.length + 1) === (name + '=')) {
                cookieValue = decodeURIComponent(cookie.substring(name.length + 1));
                break;
            }
        }
    }
    return cookieValue;
}
