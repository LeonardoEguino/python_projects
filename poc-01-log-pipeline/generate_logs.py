from datetime import datetime, timedelta, timezone
from collections.abc import Generator
import random


randomGen = random.Random(42)
def get_timestamp() -> Generator[datetime]:
    baseTime = datetime.now(timezone.utc)
    while True:
        delta = randomGen.randint(0, 72)
        timestamp = baseTime + timedelta(hours=delta)
        yield timestamp.isoformat()

def get_level(validLevels: list[str] = ['INFO', 'WARN', 'ERROR', 'CRITICAL']) -> Generator[str]:
    lastIndex = len(validLevels) -1
    while True:
        index = randomGen.randint(0, lastIndex)
        yield validLevels[index]

def get_service(services: list[str] = ['postgres', 'cache', 'web-page', 'api']) -> Generator[str]:
    lastIndex = len(services) - 1
    while True:
        index = randomGen.randint(0, lastIndex)
        yield f'{services[index]}-service'

def get_message():
    return 'some awesome log message'

def make_entry():
    timeStampGen = get_timestamp()
    levelGen = get_level()
    serviceGen = get_service()

    while True:
        timestamp = next(timeStampGen)
        level = next(levelGen)
        service = next(serviceGen)
        message = get_message()

        yield f'{timestamp} | {level} | {service} | {message}\n'

def make_corrupt_entry():
    return random.choice([' \n', 'CORRUPTED_DATA_01052026\n', '  \n'])


def generate_log_file(
        lines: int, 
        corruption_rate: float,
        file_path: str = '/home/leonardo/code/python_projects/poc-01-log-pipeline/sample.log'
    ):
    
    if lines <= 0:
        return
    
    entryGen = make_entry()

    with open(file_path, 'wt') as f:
        for i in range(lines):
            line = next(entryGen)
            
            if random.random() < corruption_rate:
                line = make_corrupt_entry()

            f.write(line)



generate_log_file(10, 0.2)