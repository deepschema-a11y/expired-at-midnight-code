"""assess.py - a ten-question certificate maturity score."""
QUESTIONS = [
    (2, "Is there one list of certificates and installations?"),
    (2, "Does every entry have an owning team?"),
    (3, "Do most public certificates renew with no person involved?"),
    (3, "Does renewal reload the service?"),
    (4, "Is served expiry monitored from outside?"),
    (4, "Does a silent renewal job raise an alert?"),
    (4, "Has a renewal failure been rehearsed?"),
    (5, "Is a second authority configured and used?"),
    (5, "Could you replace every certificate within a week?"),
    (5, "Is the hybrid key exchange status known per endpoint?"),
]

def level(answers):
    reached = 1
    for lvl in range(2, 6):
        if all(a for (q_level, _), a in zip(QUESTIONS, answers) if q_level == lvl):
            reached = lvl
        else:
            break
    return reached

if __name__ == "__main__":
    replies = [input(q + " [y/n] ").strip().lower() == "y" for _, q in QUESTIONS]
    print("level", level(replies))
