from transformers import pipeline, set_seed

def main():
    print("AI Text Story Generator")
    prompt = input("Enter a story prompt or topic: ")

    # Load GPT-2 model for text generation
    generator = pipeline("text-generation", model="gpt2")
    set_seed(42)  # Optional: for reproducible results

    # Generate story
    story = generator(prompt, max_length=150, num_return_sequences=1)

    print("\n Generated Story:\n")
    print(story[0]['generated_text'])

if __name__ == "__main__":
    main()