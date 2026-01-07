# ./pig_latin.py

import re
import logging

logging.basicConfig(level=logging.DEBUG)
logger = logging.getLogger(__name__)
logging.getLogger('asyncio').setLevel(logging.INFO)

def pig_latinize_1(phrase):
    return ' '.join([
        f'{word[1:]}-{word[0]}ay' 
        for word in phrase.split()
        if re.match(r'^[A-Za-z]+$', word)
    ])


# ./test_pig_latin.py

import pytest

def test_1():
    # should exclude words with non-word characters
    input = 'pig Latin 123pig Latin123'
    expected = 'ig-pay atin-Lay'

    actual=pig_latinize_1(input)
    
    assert actual == expected, f'e: {expected} a: {actual}'
    logger.debug('boo')
    logger.debug(f'Aloha! e: {expected} a: {actual}')
    

if __name__ == '__main__':
    pytest.main([
        "-o", 
        "log_cli=true",
        "--log-cli-level=DEBUG",
    ])
