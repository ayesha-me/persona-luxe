// ============================================================================
// Fashion AI Stylist - app.js (Frontend Logic)
// ============================================================================

// Get references to our HTML elements
const imageUploader = document.getElementById('imageUploader');
const resultsContainer = document.getElementById('results-container');

// 🎨 Utility function: Convert BGR (from Python) to CSS RGB string
function bgrToRgb(bgr) {
    return `rgb(${bgr[2]}, ${bgr[1]}, ${bgr[0]})`;
}

// 📸 Event Listener: When user uploads an image
imageUploader.addEventListener('change', (event) => {
    const file = event.target.files[0];
    if (!file) return;

    resultsContainer.innerHTML = '<p>✨ Analyzing your photo... please wait ✨</p>';

    // Prepare form data
    const formData = new FormData();
    formData.append('image', file);

    // Call backend API
    fetch('http://127.0.0.1:5000/analyze', {
        method: 'POST',
        body: formData
    })
    .then(response => response.json())
    .then(data => {
        console.log('Skin Analysis Result:', data);

        if (data.error) {
            resultsContainer.innerHTML = `<p style="color:red;">❌ ${data.error}</p>`;
        } else {
            displayResults(data);
            fetchAccessoryRecommendations(data.undertone);
        }
    })
    .catch(error => {
        console.error('Error:', error);
        resultsContainer.innerHTML = '<p style="color:red;">⚠️ Something went wrong. Please try again.</p>';
    });
});

// 🖼️ Function: Display skin tone + palette
function displayResults(data) {
    resultsContainer.innerHTML = '';

    // Undertone
    const undertoneText = document.createElement('h3');
    undertoneText.textContent = `Predicted Undertone: ${data.undertone}`;
    undertoneText.style.color = "#333";
    undertoneText.style.fontWeight = "600";
    resultsContainer.appendChild(undertoneText);

    // Palette
    const paletteTitle = document.createElement('h4');
    paletteTitle.textContent = "Suggested Color Palette:";
    resultsContainer.appendChild(paletteTitle);

    const paletteDiv = document.createElement('div');
    paletteDiv.style.display = "flex";
    paletteDiv.style.flexWrap = "wrap";
    paletteDiv.style.justifyContent = "center";

    data.recommended_palette.forEach(color => {
        const colorName = color[0];
        const colorBgr = color[1];
        const colorRgb = bgrToRgb(colorBgr);

        const swatchContainer = document.createElement('div');
        swatchContainer.style.display = 'inline-block';
        swatchContainer.style.textAlign = 'center';
        swatchContainer.style.margin = '10px';

        const swatch = document.createElement('div');
        swatch.style.width = '80px';
        swatch.style.height = '80px';
        swatch.style.borderRadius = '10px';
        swatch.style.backgroundColor = colorRgb;
        swatch.style.boxShadow = "0px 3px 6px rgba(0,0,0,0.2)";

        const name = document.createElement('p');
        name.textContent = colorName;
        name.style.fontSize = "14px";
        name.style.marginTop = "6px";

        swatchContainer.appendChild(swatch);
        swatchContainer.appendChild(name);
        paletteDiv.appendChild(swatchContainer);
    });

    resultsContainer.appendChild(paletteDiv);
}

// 💍 Function: Fetch and display accessory recommendations
function fetchAccessoryRecommendations(undertone) {
    fetch('http://127.0.0.1:5000/recommend-accessories', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ occasion: "party", topStyle: "dress", undertone })
    })
    .then(response => response.json())
    .then(data => {
        if (data.recommendations) {
            const accTitle = document.createElement('h4');
            accTitle.textContent = "Suggested Accessories:";
            resultsContainer.appendChild(accTitle);

            const accList = document.createElement('ul');
            data.recommendations.forEach(item => {
                const li = document.createElement('li');
                li.textContent = `💎 ${item}`;
                accList.appendChild(li);
            });
            resultsContainer.appendChild(accList);
        }
    })
    .catch(error => {
        console.error("Accessory API Error:", error);
    });
}
