import requests     ### NB3THOU BEHA TALABET LL INTERNET WNJIBOU MNHA MA3LOUMET
def rechercher_livre(titre):     ### FONCTION NLWJOU BEHA 3A KTOB
  titre_propre = titre.strip()     ### TNA7I  LES ESPACES
  if not titre_propre:     ### TTHABET IDHA L3ONWEN TLA3 FERA8
    print(" veuiller saisir un titre.")     ### IDHA FERA8 T5AREJLOU LMESSAGE
    return None    ### T9OS L5EDMA T3 LFONCTION
  url = "https://openlibrary.org/search.json"     ### N7OTO LIEN LI BCH NLWJOU FIH
  params ={"title": titre_propre, "limit":1}     ### NLAWJOU BL3ONWEN WT5AREJ NATIJA WA7DA
  try:    ### JARREB  NETASLOU BSERVEUR
    reponse = requests.get(url, params=params, timeout=10)  ### NB3THOU REQUEST WNSTANOUH 10 THAWANI   
    except requests.exceptions.RequestException:     ### IDHA 9ASSET LCONNEXION LPYTHON YCHED L8ALTA
        print("  Pas de connexion au réseau ou serveur injoignable.")     ### Y5ARJELNA MESSAGE KEN THAMA MOCHKLA
        return None  T9OS LCONNEXION WTRJA3

  if reponse.status_code != 200:     ### KN LCODE MRJA3CH 200 THAMA 8ALTA
    
     print(f"  Erreur serveur ({reponse.status_code}).")    ### NATB3OU L8ALTA ILLI RJ3HA SERVEUR
     return None    ### N7ABSOU LFONCTION WNRJ3OU
  data = reponse.json()    ### YBDLENA MN JSON L PYTHON
  docs = data  .get("docs",[])    ### NJBDOU MN DATA LISTA T3 KTOB ESMHA DOCS
  if not docs:      ### NTHABTOU IDHA LISTA FER8A  Y3NI MLGINA 7ATA KTEB BNAFS L3ONWEN
    
     print("aucun resultat trouve.")        ### YO5REJ LMESSAGE
     return None     ### N7ABSOU LFONCTION  
  premier = docs[0]      ### YE5DH AWL NATIJA WY7OTHA FI PREMIER
  auteurs = premier.get("auteur_name",["auteur inconnu"])      ### NEJBDOU LISTA T3 ASEMI LKOTTEEB
  return {    ### NRAJ3OU DICTIONNAIRE  MNADHEM 
    "titre":premier.get("title",titre_propre),     ### N7OTOU 3ONWEN LKTEB RASMI 
    "auteur":auteurs[0],    ### NE5DHOU ESM AWL KETEB MN LISTA
    "annee":premier.get("first_publish_year","inconnue"),     ### NEJBDOU AWL 3AM TNCHAR FIH LKTEB
  }
    

  
  
