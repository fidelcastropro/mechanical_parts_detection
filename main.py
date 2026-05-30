from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity


model=SentenceTransformer('all-MiniLM-L6-v2')

chunks = [
    "The Hubble Space Telescope was launched into low Earth orbit in 1990.",
    "Photosynthesis is the process used by plants to convert light energy into chemical energy.",
    "The Great Wall of China is not visible from space with the naked eye.",
    "Quantum computing relies on the principles of superposition and entanglement.",
    "The capital city of Australia is Canberra, not Sydney or Melbourne.",
    "DNA stands for deoxyribonucleic acid, which carries genetic instructions.",
    "The first commercial flight took place in 1914 between St. Petersburg and Tampa.",
    "Mitochondria are often referred to as the powerhouses of the cell.",
    "The Eiffel Tower can grow taller during the summer due to thermal expansion.",
    "A standard game of chess is played on an eight-by-eight grid with 64 squares.",
    "Honey never spoils because it has low moisture and high acidity.",
    "The Mariana Trench is the deepest known point in Earth's oceans.",
    "Python was created by Guido van Rossum and first released in 1991.",
    "Sound travels significantly faster through water than it does through air.",
    "The Roman Empire officially collapsed in the late fifth century AD."
]
embeddings=model.encode(chunks)
print(embeddings.shape)

query="How do plants make energy"
print(query)


query_embedding=model.encode(query)

print(query_embedding.shape)
print(query_embedding)


from sklearn.metrics.pairwise import cosine_similarity

similarities=cosine_similarity(
    [query_embedding],
    embeddings
)
print(similarities)


best_match_index=similarities.argmax()

print(chunks[best_match_index])


