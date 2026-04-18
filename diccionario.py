

persona1 ={
    "nombre": "Arnulfo",
    "edad": 5,
    "es_estudiante": True

}
persona2 ={
    "nombre": "Rosiwar",
    "edad": 59,
    "es_estudiante": False

}
persona3 ={
    "nombre": "Rosiwar",
    "edad": 100,
    "es_estudiante": True

}
persona4 ={
    "nombre": "Angelio",
    "edad": 15,
    "es_estudiante": True

}
print(persona1["nombre"])


personas= [persona1,persona2,persona3,persona4]

contador=0;
for persona in personas:
    if persona["es_estudiante"]== True:
        contador= contador+1

print(contador)

persona1["edad"] =25
persona3["edad"] =31
persona1["Altura"] = 175
persona3["Altura"] = 185
print(persona1)
print(persona3)
  