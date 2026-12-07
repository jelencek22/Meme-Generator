# Meme Generator

Spletna aplikacija za ustvarjanje memov, izdelana s Python Flask in knjižnico Pillow. Uporabnik lahko naloži sliko, doda zgornje in spodnje besedilo ter ustvari meme, ki ga lahko prenese v formatu PNG.

## Uporabljene tehnologije

- Python 3.12
- Flask
- Pillow
- Gunicorn
- Docker

## Funkcionalnosti

- Nalaganje slike prek spletnega obrazca
- Dodajanje zgornjega in spodnjega besedila
- Samodejna prilagoditev velikosti besedila
- Prikaz ustvarjenega mema
- Prenos mema v formatu PNG
- Zagon aplikacije z uporabo Dockerja

## Struktura projekta

```text
meme-generator/
├── app.py
├── requirements.txt
├── Dockerfile
├── .dockerignore
├── .gitignore
├── README.md
├── templates/
│   └── index.html
└── static/
    ├── style.css
    └── generated/
```

## Namestitev in zagon brez Dockerja

Ustvarimo virtualno okolje:

```bash
python -m venv .venv
source .venv/bin/activate
```

Namestimo potrebne knjižnice:

```bash
pip install -r requirements.txt
```

Zaženemo aplikacijo:

```bash
python app.py
```

Aplikacija je dostopna na naslovu:

`http://localhost:5000`

## Zagon z Dockerjem

Izdelamo Docker sliko:

```bash
docker build -t meme-generator .
```

Zaženemo vsebnik:

```bash
docker run -d --name meme-generator -p 5000:5000 meme-generator
```

Aplikacija je nato dostopna na naslovu:

`http://localhost:5000`

Preverimo delovanje vsebnika:

```bash
docker ps
```

Za prikaz dnevnikov:

```bash
docker logs meme-generator
```

Zaustavimo vsebnik:

```bash
docker stop meme-generator
```

Odstranimo vsebnik:

```bash
docker rm meme-generator
```

## Avtor

Projekt je izdelan v okviru študijske naloge.
