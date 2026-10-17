import unicodedata

def slugify(texto):
    texto = unicodedata.normalize('NFKD', texto).encode('ascii', 'ignore').decode('ascii').strip().lower()
    slug = ''.join(c for c in texto if c.isalnum() or c in {' ', '-'})
    return '-'.join(slug.split()) or 'publicacion'
