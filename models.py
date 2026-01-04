"""
Database Models for Scanner Car Web
Using SQLAlchemy with SQLite
"""
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

db = SQLAlchemy()


class OBDCode(db.Model):
    """Model for OBD2 Diagnostic Trouble Codes (DTCs) - SEO Optimized."""
    __tablename__ = 'obd_codes'
    
    id = db.Column(db.Integer, primary_key=True)
    code = db.Column(db.String(10), unique=True, nullable=False, index=True)
    title = db.Column(db.String(255), nullable=False)  # Título corto y descriptivo
    description = db.Column(db.Text, nullable=True)  # Explicación técnica simple
    symptoms = db.Column(db.Text, nullable=True)  # Lista de síntomas del conductor
    causes = db.Column(db.Text, nullable=True)  # Lista de posibles causas
    solutions = db.Column(db.Text, nullable=True)  # Pasos para arreglarlo
    severity = db.Column(db.String(30), default='Moderada')  # Baja, Moderada, Crítica/No conducir
    
    def __repr__(self):
        return f'<OBDCode {self.code}>'
    
    @property
    def category_name(self):
        """Get human-readable category name based on code prefix."""
        prefix = self.code[0].upper() if self.code else 'P'
        categories = {
            'P': 'Powertrain (Motor y Transmisión)',
            'B': 'Body (Carrocería)',
            'C': 'Chassis (Chasis)',
            'U': 'Network (Red de Comunicación)'
        }
        return categories.get(prefix, 'Desconocido')
    
    @property
    def category_short(self):
        """Get short category name."""
        prefix = self.code[0].upper() if self.code else 'P'
        categories = {'P': 'Powertrain', 'B': 'Body', 'C': 'Chassis', 'U': 'Network'}
        return categories.get(prefix, 'Unknown')
    
    @property
    def severity_color(self):
        """Get CSS color class based on severity."""
        colors = {
            'Baja': 'green',
            'Moderada': 'yellow',
            'Crítica/No conducir': 'red'
        }
        return colors.get(self.severity, 'gray')
