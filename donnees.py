import json     ### hya li n7awlou beha les donnees
FICHIER = "biblioteque.json"      ### esm le fichier li bch n5abou fih lktob
def charger():      ###  fonction tjibelna lktob li msajlin fi fichier
  try:       ### y7awl ye5dem stoura li t7tha wkn thama 8alta ma ytblokech le programme
    with open(FICHIER,"r",encoding="utf-8") as f:       ### y7el l fichier 
      return json.load(f)     ### ya9ra li fi west l fichier w y7awlou l donnees wyraj3ha llblasa li 3aytna feha li charger
  except FileNotFoundError:    ### idha lfichier mzel mtsn3ch jemla python yched l8alta wmay9ossech l5edma  
    return[]   ### yraja3 lista fer8a 5ater mlgech fichier gdim fih ktob
 
def sauvegarder(livres):     ### fonction te5ou liste t3 ktob bch tsajjelha
  with open(FICHIER,"w", encoding="utf-8") as f:     ### n7ellou lfichier
    json.dump(livres,f, ensure_ascii=False, indent=2)    ### yekteb lista west l fichier 
  
