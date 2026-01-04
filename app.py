"""
Scanner Car Web - OBD2 Automotive Fault Code Lookup
Flask Application
"""
from flask import Flask, render_template, request, redirect, url_for, jsonify
from models import db, OBDCode

app = Flask(__name__)
app.config['SECRET_KEY'] = 'your-secret-key-change-in-production'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///obd_codes.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)

# Create tables on first request
with app.app_context():
    db.create_all()


@app.route('/search')
def search_api():
    """API endpoint for autocomplete search. Returns JSON with max 5 results."""
    query = request.args.get('q', '').strip().upper()
    
    if len(query) < 2:
        return jsonify([])
    
    # Search by code or title (prioritize code matches)
    codes = OBDCode.query.filter(
        (OBDCode.code.ilike(f'{query}%')) |
        (OBDCode.code.ilike(f'%{query}%')) |
        (OBDCode.title.ilike(f'%{query}%'))
    ).limit(5).all()
    
    # Format response for autocomplete
    results = [{
        'code': code.code,
        'title': code.title,
        'severity': code.severity,
        'url': url_for('code_detail', code_id=code.code)
    } for code in codes]
    
    return jsonify(results)


@app.route('/')
def home():
    """Home page with search functionality and smart redirect."""
    query = request.args.get('q', '').strip().upper()
    scroll_to_results = False
    
    if query:
        # First, check for exact match (case-insensitive)
        exact_match = OBDCode.query.filter(OBDCode.code.ilike(query)).first()
        
        if exact_match:
            # Smart Redirect: If exact match found, redirect directly to detail page
            return redirect(url_for('code_detail', code_id=exact_match.code))
        
        # No exact match, search by code, title, description or causes
        codes = OBDCode.query.filter(
            (OBDCode.code.ilike(f'%{query}%')) |
            (OBDCode.title.ilike(f'%{query}%')) |
            (OBDCode.description.ilike(f'%{query}%')) |
            (OBDCode.causes.ilike(f'%{query}%'))
        ).limit(50).all()
        scroll_to_results = True  # Flag to trigger smooth scroll
    else:
        # Show recent/popular codes on home
        codes = OBDCode.query.limit(12).all()
    
    return render_template('index.html', codes=codes, query=query, scroll_to_results=scroll_to_results)


@app.route('/code/<code_id>')
def code_detail(code_id):
    """Detail page for a specific OBD2 code."""
    code = OBDCode.query.filter_by(code=code_id.upper()).first_or_404()
    
    # Get related codes (same category)
    category = code.code[0] if code.code else 'P'
    related_codes = OBDCode.query.filter(
        OBDCode.code.startswith(category),
        OBDCode.id != code.id
    ).limit(6).all()
    
    return render_template('detail.html', code=code, related_codes=related_codes)


@app.route('/category/<category>')
def category_view(category):
    """View all codes in a category."""
    category = category.upper()
    valid_categories = {
        'P': 'Powertrain (Motor y Transmisión)',
        'B': 'Body (Carrocería)',
        'C': 'Chassis (Chasis)',
        'U': 'Network (Red de Comunicación)'
    }
    
    if category not in valid_categories:
        return redirect(url_for('home'))
    
    codes = OBDCode.query.filter(OBDCode.code.startswith(category)).all()
    category_name = valid_categories[category]
    
    # Pass category info separately so search input stays clean
    return render_template('index.html', 
                           codes=codes, 
                           query='',  # Keep search input empty
                           category_name=category_name,
                           category_char=category,
                           is_category_view=True)


@app.errorhandler(404)
def page_not_found(e):
    """Handle 404 errors."""
    return render_template('index.html', codes=[], query='', error='Código no encontrado'), 404


if __name__ == '__main__':
    app.run(debug=True, port=5000)
