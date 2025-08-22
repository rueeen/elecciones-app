from django.db import models

# Create your models here.
class Candidato:
    def __init__(self, nombre, apellido, votos):
        self.nombre = nombre
        self.apellido = apellido
        self.votos = votos
        
class Elecciones:
    def __init__(self):
        self.lista = []
        
    def buscar_candidato(self, nombre, apellido):
        for c in self.lista:
            if c.nombre == nombre and c.apellido == apellido:
                return c
        return None
    
    def inscribir(self, candidato):
        if self.buscar_candidato(candidato.nombre, candidato.apellido) is None:
            self.lista.append(candidato)
            return {'message': 'Candidato registrado con exito.'}
        return {'error': 'Candidato ya se encuentra registrado.'}
    
    def registro(self, nombre, apellido):
        candidato = self.buscar_candidato(nombre, apellido)
        if candidato is None:
            return {'error': 'Candidato no encontrado'}
        candidato.votos += 1
        return {'message': 'Voto registrado con exito'}
    
    def resultados(self):
        votos_maximos = 0
        # compresion de lista
        # maximos = max(self.lista, c=lambda if c.votos >...)
        for c in self.lista:
            if c.votos > votos_maximos:
                votos_maximos = c.votos
        
        # compresion de la expresion
        ganadores = []
        for c in self.lista:
            if c.votos == votos_maximos:
                ganadores.append(c)
                
        if len(ganadores) > 1:
            return {'message': 'Empate. Hay segunda vuelta'}
        return {'message': f'El ganador es {ganadores[0].nombre} {ganadores[0].apellido} con {ganadores[0].votos} votos'  }