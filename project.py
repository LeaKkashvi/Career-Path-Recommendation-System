# Career Path Recommendation System

def run_career_system(user_name, knows_fundamentals):
    # 1. Define the career domains and scores
    domains = {
        "Data Analytics": 0,
        "UI/UX": 0,
        "AI/ML": 0,
        "Web Development": 0,
        "Cybersecurity": 0,
        "Cloud Computing & DevOps": 0,
        "Mobile App Development": 0,
        "Game Development": 0,
        "IOT": 0,
        "Quantum Computing": 0
    }
    
    # Descriptions for the final recommendation display
    domain_details = {
        "Data Analytics": "You love finding insights, working with metrics, and creating visual charts.",
        "UI/UX": "You are creative, empathetic, and care about design layouts and user behavior.",
        "AI/ML": "You enjoy advanced math, predictive statistics, automation, and intelligent agents.",
        "Web Development": "You enjoy building functional applications, writing logical code, and creating websites.",
        "Cybersecurity": "You love problem-solving, protecting infrastructure, digital forensics, and network defenses.",
        "Cloud Computing & DevOps": "You enjoy designing scalable infrastructure, automating deployment pipelines, and managing cloud resources with smooth system integration.",
        "Mobile App Development": "You love building software that fits in a pocket, optimizing mobile performance, and touch interactions.",
        "Game Development": "You are passionate about physics, interactive storytelling, graphics engines, and game mechanics.",
        "IOT": "You like bridging hardware and software, sensor networks, and smart automation systems.",
        "Quantum Computing": "You enjoy cutting-edge physics, advanced algorithm structures, and pushing computing past classical limits."
    }

    # 2. Multi-choice questions
    questions = [
        {
            "text": "Which project sounds most exciting to work on?",
            "options": {
                "A": ("Finding patterns in user data to improve sales", "Data Analytics"),
                "B": ("Designing the interface and navigation wireframe for an application", "UI/UX"),
                "C": ("Training a neural network to recognize faces or generate text", "AI/ML"),
                "D": ("Coding a full-stack responsive web dashboard from scratch", "Web Development"),
                "E": ("Simulating network attacks to test corporate server defenses", "Cybersecurity"),
                "F": ("Configuring cloud infrastructure and automating deployment pipelines", "Cloud Computing & DevOps"),
                "G": ("Publishing a native iOS/Android utility app to the app store", "Mobile App Development"),
                "H": ("Coding the movement mechanics and enemy AI in a 3D engine", "Game Development"),
                "I": ("Programming a micro-controller to turn on smart house lights", "IOT"),
                "J": ("Designing mathematical matrix algorithms for subatomic systems", "Quantum Computing")
            }
        },
        {
            "text": "What type of technical challenges do you prefer solving?",
            "options": {
                "A": ("Cleaning messy raw information to construct clean metric reports", "Data Analytics"),
                "B": ("Fixing a high drop-off rate on a confusing application page", "UI/UX"),
                "C": ("Fine-tuning weights and biases to improve predictive accuracy", "AI/ML"),
                "D": ("Debugging backend database queries and routing API requests", "Web Development"),
                "E": ("Analyzing malware scripts and locating code vulnerabilities", "Cybersecurity"),
                "F": ("Setting up cloud clusters and automating infrastructure maintenance", "Cloud Computing & DevOps"),
                "G": ("Optimizing battery drain and screen layouts for smaller screens", "Mobile App Development"),
                "H": ("Optimizing framerates, rendering, and spatial collider boundaries", "Game Development"),
                "I": ("Reducing data packet loss across Bluetooth or Wi-Fi sensors", "IOT"),
                "J": ("Simulating complex physics states using probability principles", "Quantum Computing")
            }
        },
        {
            "text": "Pick your favorite set of toolkits, platforms, or systems:",
            "options": {
                "A": ("Pandas, SQL, Tableau, PowerBI", "Data Analytics"),
                "B": ("Figma, Sketch, Interaction Patterns, User Testing", "UI/UX"),
                "C": ("PyTorch, TensorFlow, Scikit-Learn, Statistics", "AI/ML"),
                "D": ("HTML/CSS, JavaScript, React, Node.js", "Web Development"),
                "E": ("Metasploit, Wireshark, Firewalls, Penetration Tools", "Cybersecurity"),
                "F": ("AWS, Azure, Kubernetes, Docker, GitHub Actions", "Cloud Computing & DevOps"),
                "G": ("Swift, Kotlin, Flutter, React Native", "Mobile App Development"),
                "H": ("Unity, Unreal Engine, C++, Blender assets", "Game Development"),
                "I": ("Raspberry Pi, Arduino, MQTT, Embedded C", "IOT"),
                "J": ("Qiskit, Cirq, Linear Algebra, Complex Numbers", "Quantum Computing")
            }
        }
    ]

    
    # 3. Collect user input
    i = 1
    for q in questions:
        print("Question", i, ":", q['text'], "\n")
        
        for letter in sorted(q['options'].keys()):
            choice_data = q['options'][letter]
            print("  [" + letter + "]", choice_data[0])
        print()
        
        valid_letters = sorted(q['options'].keys())
        while True:
            u = input("Your answer (A-" + max(valid_letters) + "): ").strip().upper()
            if u in q['options']:
                selected_domain = q['options'][u][1]
                domains[selected_domain] += 1
                break
            else:
                print("Invalid option. Please enter a valid letter between A and", max(valid_letters))
        print("-" * 75)
        i += 1

    # 4. Calculate final scores and percentages
    totalq = len(questions)
    
    print("\n" + "=" * 75)
    print("              YOUR SCORE REPORT            ")
    print("=" * 75)
    
    for domain, score in domains.items():
        percentage = (score / totalq) * 100
        p = round(percentage, 1)
        print(domain + ":", str(p) + "% Match")
    print("=" * 75)

    # 5.Highest scoring domain
    recommended = max(domains, key=domains.get)
    
    if domains[recommended] == 0:
        print("\nWe couldn't determine a clear preference for", user_name + ". Try exploring Web Development to get started!")
    else:
        print("\n TOP RECOMMENDATION:", recommended.upper())
        print("Why this fits you:", domain_details[recommended])
        if fundamentals:
            print("Thanks,", user_name + ".", "Since you already know coding fundamentals, you can start building projects in this area.")
        else:
            print("Thanks,", user_name + ".", "If you don't yet know coding fundamentals, consider starting with basic programming courses and tutorials before diving deep.")
        print("=" * 75)

def system():
    print("=" * 75)
    print("         WELCOME TO THE CAREER PATH RECOMMENDATION SYSTEM       ")
    print("=" * 75)

    
    # Collecting simple user details to personalize the experience
    
    name = input("Enter your name: ")
    if name == "":
        name = "User"


    global fundamentals
    fundamentals = None
    while True:
        ans = input("Do you know coding fundamentals (yes/no)? ").strip().lower()
        if ans in ("yes", "y"):
            fundamentals = True
            print("Thats great! You can start exploring tech domains right away.")
            break
        if ans in ("no", "n"):
            fundamentals = False
            print("That's okay! You can start with basic programming courses and tutorials to build your coding fundamentals.")
            break
        print("Please answer 'yes' or 'no'.")
    
    print("\n Answer the questions below to see which tech domain fits you best.\n")

    run_career_system(name, fundamentals)


if __name__ == "__main__":
    system()

    
