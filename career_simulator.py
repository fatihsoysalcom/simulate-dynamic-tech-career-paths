import random

# Define a set of common tech domains/specializations
TECH_DOMAINS = [
    "Web Development (Frontend)",
    "Web Development (Backend)",
    "Mobile Development (iOS/Android)",
    "Artificial Intelligence/Machine Learning",
    "Data Science/Analytics",
    "Cloud Engineering (DevOps)",
    "Cybersecurity",
    "UX/UI Design",
    "Blockchain/Distributed Ledger Tech",
    "Game Development",
    "Embedded Systems/IoT",
    "VR/AR Development"
]

def simulate_career_turn(current_domain: str, all_domains: list) -> tuple[str, str]:
    """
    Simulates a career turn, potentially leading to a new domain.
    Emphasizes the "unexpected" nature of tech career pivots.
    """
    
    # 20% chance to stay in the current domain, deepening expertise
    if random.random() < 0.2:
        return current_domain, f"decided to deepen their expertise in {current_domain}."

    # Otherwise, an unexpected turn occurs.
    # Pick a new domain that is different from the current one.
    possible_new_domains = [d for d in all_domains if d != current_domain]
    if not possible_new_domains:
        # Fallback in case there are no other domains (shouldn't happen with TECH_DOMAINS)
        return current_domain, "couldn't find new domains to pivot to, stayed put."

    new_domain = random.choice(possible_new_domains)
    
    # Generate a reason for the unexpected turn, reflecting the article's theme.
    reason_templates = [
        "discovered a new passion for {new_domain_lower}",
        "an unexpected opportunity arose in the field of {new_domain_lower}",
        "realized the potential of {new_domain_lower} and decided to pivot",
        "found themselves drawn to the challenges of {new_domain_lower}",
        "decided to apply their skills in the rapidly growing area of {new_domain_lower}",
        "a startup offered a unique role in {new_domain_lower} that was too exciting to pass up"
    ]
    
    reason = random.choice(reason_templates).format(new_domain_lower=new_domain.lower())
    
    return new_domain, reason

def main():
    print("--- Simulating a Tech Career Journey with Unexpected Turns ---")
    print("Article Theme: Adapting to dynamic tech industry, unexpected career pivots.")
    print("-" * 60)

    initial_domain = random.choice(TECH_DOMAINS)
    current_domain = initial_domain
    
    print(f"Year 0: Starting as a {initial_domain}.")
    
    num_years = random.randint(4, 10) # Simulate 4 to 10 years of career
    
    for year in range(1, num_years + 1):
        print(f"\nYear {year}:")
        
        new_domain, turn_reason = simulate_career_turn(current_domain, TECH_DOMAINS)
        
        if new_domain == current_domain:
            # Illustrates deepening expertise or staying in a role
            print(f"  Still focused on {current_domain}. The industry often rewards deeper specialization.")
        else:
            # Illustrates an unexpected pivot or transition, central to the article's theme
            print(f"  After working in {current_domain}, they {turn_reason}.") # Article concept: unexpected turn
            print(f"  Now specializing in: {new_domain}.") # Article concept: new specialization
            current_domain = new_domain
            
    print("\n" + "-" * 60)
    print(f"End of simulation. Final specialization: {current_domain}.")
    print("This journey illustrates how tech careers often evolve in surprising and dynamic ways,")
    print("reflecting the article's discussion on unexpected turns in professional paths.")

if __name__ == "__main__":
    main()
