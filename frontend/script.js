// Personal Health Coach Frontend JS
// Connects UI forms to backend API endpoints

const API_BASE = '/api/v1';

// Utility: Show toast
function showToast(msg, type = 'info') {
    let toast = document.getElementById('toast');
    if (!toast) {
        toast = document.createElement('div');
        toast.id = 'toast';
        toast.className = 'toast';
        document.body.appendChild(toast);
    }
    toast.textContent = msg;
    toast.className = `toast active ${type}`;
    setTimeout(() => toast.className = 'toast', 3000);
}

// Nutrition Recommendation
async function getNutritionRecommendations() {
    const userName = document.getElementById('userName').value;
    if (!userName) return showToast('Please enter your name in profile', 'warning');
    try {
        const res = await fetch(`${API_BASE}/nutrition/recommendations?user_id=${encodeURIComponent(userName)}`);
        if (!res.ok) throw new Error('API error');
        const data = await res.json();
        document.getElementById('nutritionOutput').innerHTML = `<pre>${JSON.stringify(data, null, 2)}</pre>`;
        showToast('Nutrition recommendations loaded!', 'success');
    } catch (e) {
        showToast('Failed to fetch nutrition recommendations', 'error');
    }
}

document.addEventListener('DOMContentLoaded', () => {
    // Nutrition rec button
    const btn = document.getElementById('getNutritionRecs');
    if (btn) btn.addEventListener('click', getNutritionRecommendations);
});

// You can add similar handlers for exercise, sleep, goals, etc.
