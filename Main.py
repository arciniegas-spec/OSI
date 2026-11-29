meme_dict = {
    "67": "Meme hiper mega ultra quemado que fue fundado en 2025 odiado por la comunidad",
    "XD": "Una respuesta para reirse de algo gracioso",
}

word = input("Escribe una palabra que no entiendas (¡con mayúsculas!): ")

if word in meme_dict.keys():
    print(meme_dict[word])
else:
    print("palabra no encontrada😶‍🌫️")
