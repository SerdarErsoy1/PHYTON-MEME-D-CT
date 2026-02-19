meme_dict = {
    "CRINGE": "Utandırıcı bir durum",
    "LOL": "Çok komik",
    "SHEESH": "Şaşırma ifadesi"
}


word = input("Bir kelime yazın: ")

if word in meme_dict:
    print(meme_dict[word])
else:
    print("Bu kelime sözlükte yok.")
