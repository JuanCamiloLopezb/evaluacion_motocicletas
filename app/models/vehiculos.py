from app import db

class Vehiculo(db.Model):
    __tablename__ = 'vehiculos'
    
    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    marca = db.Column(db.String(100), nullable=False)
    modelo = db.Column(db.String(100), nullable=False)
    precio = db.Column(db.Numeric(12, 2), nullable=False)
    cilindraje = db.Column(db.String(50))
    estado = db.Column(db.Enum('disponible', 'vendido'), default='disponible')

    def __repr__(self):
        return f"<Vehiculo {self.marca} {self.modelo}>"