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


def make_valid_entry(random: Random) -> Generator[str]:
    timeStampGen = get_timestamp(random)

    while True:
        timestamp = next(timeStampGen)
        level = random.choice(['INFO', 'WARN', 'ERROR', 'CRITICAL'])
        service = random.choice(['postgres', 'cache', 'web-page', 'api'])
        message = random.choice(["User logged in", "Timeout reached", "Query executed"])

        yield f'{timestamp} | {level} | {service} | {message}'

def make_corr_entry(random: Random) -> str:
    return random.choice(['', 'CORRUPTED_DATA_01052026', '  '])

def are_corr_lines_left(corr_left: int, lines_left: float, random: Random) -> bool:
    return corr_left > 0 and random.random() < (corr_left / lines_left)

def generate_lines(lines: int, corr_rate: float) -> Generator[str]:
    randomRate = Random()

    entryGen = make_valid_entry(randomRate)
    corr_remaining = int(lines * corr_rate)

    for remaining in range(lines, 0, -1):
        if are_corr_lines_left(corr_remaining, remaining, randomRate):
            corr_remaining -= 1
            yield make_corr_entry(randomRate)
        else:
            yield next(entryGen)

def generate_log_file(
        lines: int, 
        corr_rate: float,
        file_path: str
    ):
    
    if lines <= 0:
        return

    with open(file_path, 'wt', encoding='utf-8') as f:
        for line in generate_lines(lines, corr_rate):
            f.write(line + '\n')


FILE_PATH = Path.cwd() / 'sample.log'
generate_log_file(10, 0.2, FILE_PATH)
