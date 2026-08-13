import random

OUTPUT_FILE = "C:\\Users\\researcher\\Desktop\\result.txt"

def run_experiment():
    value = random.random()

    file = open(OUTPUT_FILE, "w")
    file.write(str(value))
