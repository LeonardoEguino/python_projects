from datetime import datetime, timedelta, timezone
from collections.abc import Generator
from random import Random
from pathlib import Path

def get_timestamp(random: Random) -> Generator[datetime]:
    baseTime = datetime.now(timezone.utc)
    while True:
        delta = random.randint(0, 72)
        timestamp = baseTime + timedelta(hours=delta)
        yield timestamp.isoformat()


def make_entry(random: Random) -> Generator[str]:
    timeStampGen = get_timestamp(random)

    while True:
        timestamp = next(timeStampGen)
        level = random.choice(['INFO', 'WARN', 'ERROR', 'CRITICAL'])
        service = random.choice(['postgres', 'cache', 'web-page', 'api'])
        message = random.choice(["User logged in", "Timeout reached", "Query executed"])

        yield f'{timestamp} | {level} | {service} | {message}\n'

def make_corrupt_entry(random: Random) -> str:
    return random.choice([' \n', 'CORRUPTED_DATA_01052026\n', '  \n'])

def generate_log_file(
        lines: int, 
        corruption_rate: float,
        file_path: str
    ):
    
    if lines <= 0:
        return

    with open(file_path, 'wt') as f:

        randomVariation = Random(42)
        randomRate = Random()

        entryGen = make_entry(randomVariation)
        
        for i in range(lines):
            line = next(entryGen)
            
            if randomRate.random() < corruption_rate:
                line = make_corrupt_entry(randomVariation)

            f.write(line)



FILE_PATH = Path.cwd() / 'sample.log'
generate_log_file(10, 0.2, FILE_PATH)

# How do I ensure the corruption percentage? (sometimes with given corruption_rate, the code generates 100% correct lines)