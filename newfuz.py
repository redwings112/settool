import random
import string
import sys
from typing import Set

# --- Configuration ---
OUTPUT_FILENAME = "hybrid_wordlist.txt"
TARGET_WORD_COUNT = 10000

# Base characters for high complexity (72 characters total)
LOWERCASE = string.ascii_lowercase
UPPERCASE = string.ascii_uppercase
DIGITS = string.digits
# A slightly shorter, but still common, set of special characters for mutation
SPECIAL_CHARS = "!@#$%"
FULL_CHARSET = LOWERCASE + UPPERCASE + DIGITS + SPECIAL_CHARS

# Expanded list of common words, Bible terms, action verbs, and English names for robust base words
BASE_WORDS = [
    # Existing Common Words (50 words)
    "password", "admin", "secure", "user", "secret", "qwert", "welcome",
    "dragon", "tiger", "master", "access", "shadow", "winter", "summer",
    "spring", "autumn", "project", "client", "develop", "system", "login",
    "keyboard", "computer", "network", "server", "firewall", "router",
    "mobile", "phone", "email", "website", "portal", "finance", "business",
    "manager", "employee", "birthday", "street", "house", "apartment",
    "dollar", "check", "trophy", "champion", "victory", "guardian",
    "sentinel", "phoenix", "unicorn", "sapphire",

    # Added Bible/Theological Words (50 words)
    "jesus", "christ", "god", "holy", "spirit", "faith", "heaven", "angel",
    "cross", "church", "pray", "adam", "eve", "noah", "moses", "david",
    "isaac", "abraham", "king", "lord", "hallelujah", "amen", "glory",
    "prophet", "disciple", "apostle", "gospel", "bible", "scripture",
    "redemption", "salvation", "sermon", "miracle", "forgive", "grace",
    "mercy", "peace", "hope", "shepherd", "lamb", "covenant", "genesis",
    "exodus", "psalm", "proverb", "revelation", "israel", "jerusalem",
    "nazareth", "sinai",

    # Added Action Words (Verbs) (50 words)
    "run", "jump", "hide", "fight", "create", "destroy", "open", "close",
    "send", "receive", "walk", "sing", "talk", "dance", "eat", "drink",
    "write", "read", "start", "stop", "move", "build", "search", "enter",
    "escape", "attack", "defend", "travel", "climb", "slide", "drive",
    "fly", "sail", "paddle", "invent", "discover", "examine", "record",
    "listen", "speak", "repair", "fix", "deliver", "guard", "protect",
    "guide", "teach", "learn", "imagine", "dream",

   #Christian Names
   "Aaron", "Abraham", "Adam", "Andrew", "Barnabas", "Benjamin", "Caleb",
   "Daniel", "David", "Elijah", "Emmanuel", "Gabriel", "Isaac", "Jacob", "James",
   "Jeremiah", "Jesse", "Joseph", "Joshua", "Jude", "Lucas", "Mark", "Matthew",
   "Michael", "Nathan", "Noah", "Paul", "Peter", "Philip", "Samuel", "Simon", "Stephen",
   "Thomas", "Timothy", "Zachary", "Augustine", "Benedict", "Blaise", "Christian", "Christopher",
   "Clement", "Dominic", "Francis", "Ignatius", "Julian", "Leo", "Louis", "Patrick", "Sebastian",
   "Theodore", "Victor", "Vincent", "Abigail", "Anna", "Chloe", "Deborah", "Delilah", "Dinah",
   "Elizabeth", "Esther", "Eve", "Hannah", "Jael", "Jemima", "Joanna", "Judith", "Leah", "Lydia",
   "Magdalene", "Martha", "Mary", "Naomi", "Phoebe", "Priscilla", "Rachel", "Rebecca", "Ruth",
   "Salome", "Sarah", "Shiloh", "Susanna", "Tabitha", "Catherine", "Cecilia", "Clare", "Georgia",
   "Grace", "Helen", "Hope", "Joan", "Lucy", "Rose", "Teresa", "Angel", "Charity", "Faith", "Gloria",
   "Jordan", "Keziah", "Trinity"

   #Pet Names
   "Astro", "Bandit", "Barnaby", "Beanie", "Bear", "Bella", "Biscuit", "Blaze", "Boomer", "Brownie",
   "Bubbles", "Buddy", "Captain", "Chewie", "Chloe", "Coco", "Copper", "Daisy", "Dixie", "Dude", "Fido",
   "Finn", "Flash", "Foxy", "Gizmo", "Goldie", "Goose", "Gus", "Hank", "Harley", "Honey", "Jasper", "Jax",
   "Jinx", "Kiki", "Koda", "Lady", "Leo", "Lola", "Lucky", "Luna", "Max", "Milo", "Moose", "Nala", "Nemo",
   "Olive", "Oreo", "Patches", "Penny", "Pepper", "Pip", "Pixie", "Poe", "Prince", "Puma", "Quinn", "Rascal",
   "Rex", "Rocky", "Rolo", "Romeo", "Roxy", "Ruby", "Sadie", "Sammy", "Scout", "Shadow", "Sheba", "Skippy",
   "Smokey", "Snickers", "Sparky", "Stella", "Sugar", "Sunny", "Toby", "Trigger", "Tucker", "Waffles", "Whiskey",
   "Willow", "Winnie", "Yoda", "Ziggy", "Zoe"

   #English Nameste
   "Alistair", "Alice", "Amelia", "Archie", "Arthur", "Beatrice", "Bernard", "Brenda", "Beryl", "Charles",
   "Charlotte", "Daisy", "Edith", "Edward", "Eleanor", "Elizabeth", "Emily", "Evelyn", "Felicity", "Florence",
   "Frederick", "Geoffrey", "George", "Geraldine", "Graham", "Harold", "Harriet", "Henry", "Hugh", "Imogen",
   "Iris", "Ivy", "James", "Jane", "Jasper", "Jeremy", "Jessica", "John", "Josephine", "Kate", "Lawrence", "Lewis",
   "Lily", "Louisa", "Mabel", "Margaret", "Martha", "Mary", "Matilda", "Michael", "Millie", "Nancy", "Nigel", "Olivia",
   "Oliver", "Penelope", "Percival", "Philippa", "Phyllis", "Poppy", "Prudence", "Quentin", "Raymond", "Rebecca",
   "Reginald", "Richard", "Robert", "Rosemary", "Rupert", "Ruth", "Samuel", "Sarah", "Sebastian", "Stanley", "Stella",
   "Sybil", "Theodore", "Thomas", "Timothy", "Ursula", "Victoria", "Violet", "Walter", "William", "Winifred", "Winston",
   "Zoe"

    # Added English Names (100 words)
    "James", "Mary", "John", "Patricia", "Robert", "Jennifer", "Michael", "Linda",
    "William", "Elizabeth", "David", "Barbara", "Richard", "Susan", "Joseph",
    "Jessica", "Thomas", "Sarah", "Charles", "Karen", "Christopher", "Nancy",
    "Daniel", "Lisa", "Paul", "Margaret", "Mark", "Sandra", "Donald", "Ashley",
    "George", "Kim", "Kenneth", "Emily", "Steven", "Donna", "Edward", "Michelle",
    "Brian", "Carol", "Ronald", "Amanda", "Anthony", "Melissa", "Kevin",
    "Deborah", "Jason", "Rebecca", "Matthew", "Laura", "Gary", "Stephanie",
    "Timothy", "Sharon", "Eric", "Cynthia", "Jonathan", "Kathleen", "Larry",
    "Helen", "Jeffrey", "Amy", "Frank", "Shirley", "Scott", "Angela", "Stephen",
    "Anna", "Andrew", "Brenda", "Raymond", "Pamela", "Joshua", "Nicole",
    "Dennis", "Catherine", "Jerry", "Christine", "Tyler", "Janet", "Henry",
    "Debra", "Aaron", "Carolyn", "Jeremy", "Samantha", "Adam", "Maria",
    "Samuel", "Heather", "Peter", "Diana", "Patrick", "Julie", "Kyle",
    "Emma", "Juan", "Christina", "Roger", "Kelly"
]
# ---------------------

def generate_random_chars(length: int) -> str:
    """Generates a string of random characters from the full set."""
    return ''.join(random.choice(FULL_CHARSET) for _ in range(length))

def mutate_word(base_word: str) -> str:
    """
    Mutates a base dictionary word by adding random prefixes/suffixes
    and inserting random special characters/numbers.
    """
    mutated_word = base_word

    # 1. Randomly apply Leet Speak substitutions (e.g., 'a' -> '4', 's' -> '$')
    leet_map = {'a': '4', 'e': '3', 'i': '1', 'o': '0', 's': '$', 't': '7'}
    for original, substitution in leet_map.items():
        if random.random() < 0.25: # 25% chance of substitution
            mutated_word = mutated_word.replace(original, substitution)

    # 2. Randomly change case (e.g., "password" -> "PassWord")
    if random.random() < 0.5: # 50% chance of random capitalization
        mutated_word = ''.join(
            c.upper() if random.random() < 0.5 else c.lower()
            for c in mutated_word
        )

    # 3. Add random prefix or suffix of 2 to 4 characters
    prefix_length = random.randint(2, 4)
    suffix_length = random.randint(2, 4)

    # Decide whether to add a prefix, suffix, or both
    if random.random() < 0.33:
        # Add prefix
        mutated_word = generate_random_chars(prefix_length) + mutated_word
    elif random.random() < 0.66:
        # Add suffix
        mutated_word = mutated_word + generate_random_chars(suffix_length)
    else:
        # Add both
        mutated_word = generate_random_chars(prefix_length) + mutated_word + generate_random_chars(suffix_length)

    # 4. Ensure minimum length (e.g., 6) if mutation was weak
    min_final_length = 6
    if len(mutated_word) < min_final_length:
        mutated_word += generate_random_chars(min_final_length - len(mutated_word))

    return mutated_word

def generate_hybrid_wordlist():
    """Generates and saves the final wordlist."""
    wordlist: Set[str] = set()
    attempts = 0

    print(f"[*] Starting generation of {TARGET_WORD_COUNT} unique hybrid words...")

    while len(wordlist) < TARGET_WORD_COUNT and attempts < TARGET_WORD_COUNT * 5:
        base_word = random.choice(BASE_WORDS)
        new_word = mutate_word(base_word)
        wordlist.add(new_word)
        attempts += 1

        # Display progress
        if len(wordlist) % 500 == 0 and len(wordlist) > 0:
            sys.stdout.write(f"\r[+] Generated {len(wordlist):,}/{TARGET_WORD_COUNT:,} unique words.")
            sys.stdout.flush()

    if len(wordlist) < TARGET_WORD_COUNT:
        print(f"\n[!] WARNING: Could only generate {len(wordlist):,} unique words within the attempt limit.")

    print(f"\n[*] Saving {len(wordlist):,} words to {OUTPUT_FILENAME}...")

    with open(OUTPUT_FILENAME, 'w') as f:
        for word in wordlist:
            f.write(word + '\n')

    print(f"[+] Wordlist generation complete. File saved: {OUTPUT_FILENAME}")

if __name__ == "__main__":
    generate_hybrid_wordlist()
