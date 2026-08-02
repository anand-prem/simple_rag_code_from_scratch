from pathlib import Path
import ollama

EMBEDDING_MODEL = 'hf.co/CompendiumLabs/bge-base-en-v1.5-gguf'
LANGUAGE_MODEL = 'hf.co/bartowski/Llama-3.2-1B-Instruct-GGUF'
DATA_PATH = Path(__file__).resolve().parent.parent.parent / "data" / "cat-facts.txt"

# Each element in the VECTOR_DB will be a tuple (chunk, embedding)
# The embedding is a list of floats, for example: [0.1, 0.04, -0.34, 0.21, ...]
VECTOR_DB = []


def load_dataset(path: Path = DATA_PATH) -> list[str]:
    with open(path, "r") as file:
        dataset = file.readlines()
    print(f"Loaded {len(dataset)} entries")
    return dataset


def get_embedding(data) -> list[float]:
    embedding = ollama.embed(model=EMBEDDING_MODEL, input=data)['embeddings'][0]
    return embedding


def add_chunk_to_database(chunk) -> None:
    embedding = get_embedding(chunk)
    VECTOR_DB.append((chunk, embedding))
    

def calculate_embedding_vectors() -> None:
    dataset = load_dataset()
    dataset_length = len(dataset)
    for i, chunk in enumerate(dataset):
        add_chunk_to_database(chunk)
        print(f'Added chunk {i+1}/{dataset_length} to the database')


def calculate_cosine_similarity(a, b) -> float:
    dot_product = sum([x * y for x, y in zip(a, b)])
    norm_a = sum([x ** 2 for x in a]) ** 0.5
    norm_b = sum([x ** 2 for x in b]) ** 0.5
    return dot_product / (norm_a * norm_b)


def retrieve_chunks(query, top_n=3) -> list[str]:
    query_embedding = get_embedding(query)
    # temporary list to store (chunk, similarity) pairs
    similarities = []
    for chunk, embedding in VECTOR_DB:
        similarity = calculate_cosine_similarity(query_embedding, embedding)
        similarities.append((chunk, similarity))

    # sort by similarity in descending order, because higher similarity means more relevant chunks
    similarities.sort(key=lambda x: x[1], reverse=True)

    # finally, return the top N most relevant chunks
    return similarities[:top_n]


def main() -> None:
    calculate_embedding_vectors()
    input_query = input('Ask me a question: ')
    retrieved_knowledge = retrieve_chunks(input_query)
    print('Retrieved knowledge:')
    for chunk, similarity in retrieved_knowledge:
        print(f' - (similarity: {similarity:.2f}) {chunk}')

    instruction_prompt = f'''You are a helpful chatbot.
    Use only the following pieces of context to answer the question. Don't make up any new information:
    {'\n'.join([f' - {chunk}' for chunk, similarity in retrieved_knowledge])}
    '''

    stream = ollama.chat(
        model=LANGUAGE_MODEL,
        messages=[
            {'role': 'system', 'content': instruction_prompt},
            {'role': 'user', 'content': input_query},
        ],
        stream=True,
    )

    # print the response from the chatbot in real-time
    print('Chatbot response:')

    for chunk in stream:
        print(chunk['message']['content'], end='', flush=True)


if __name__ == "__main__":
    main()
