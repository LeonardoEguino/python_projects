from datetime import datetime, timedelta
from collections.abc import Generator
import random


randomGen = random.Random(42)
def get_timestamp() -> Generator[datetime]:
    baseTime = datetime.now()
    while True:
        delta = randomGen.randint(0, 72)
        yield baseTime + timedelta(hours=delta)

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


entryGen = make_entry()
for i in range(5):
    print(next(entryGen), end='')