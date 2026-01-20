from flask import Flask, render_template, request
from undertone_logic import calculate_season
from color_recommender import get_recommendations

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/recommend', methods=['POST'])
def recommend():
    # 1. Get data from the luxury cards in index.html
    veins = request.form.get('veins')
    jewelry = request.form.get('jewelry')
    sun = request.form.get('sun')
    contrast = request.form.get('contrast')
    
    # 2. Logic to find the season
    season = calculate_season(veins, jewelry, sun, contrast)
    
    # 3. Get the color data (palettes, style tips, etc.)
    recommendation_data = get_recommendations(season)
    
    # FIX: We pass the variable as 'data' so result.html can find it
    return render_template('result.html', data=recommendation_data, season=season)

if __name__ == '__main__':
    app.run(debug=True)