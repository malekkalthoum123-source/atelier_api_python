import json
FICHIER = "biblioteque.json"
def charger():
  try:
    with open(FICHIER,"r",encoding="utf-8") as f:
      return json.load(f)
  except FileNotFoundError:
    return[]
 
def sauvegarder(livres):
  with open(FICHIER,"w", encoding="utf-8") as f:
    json.dump(livres,f, ensure_ascii=False, indent=2)
  
