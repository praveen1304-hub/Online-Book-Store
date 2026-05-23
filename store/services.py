import json
import os
import urllib.error
import urllib.request
import logging
from pathlib import Path

logger = logging.getLogger(__name__)

try:
    from dotenv import load_dotenv
    env_file = Path(__file__).resolve().parent.parent / '.env'
    if env_file.exists():
        load_dotenv(env_file)
except ImportError:
    pass

GEMINI_API_KEY = os.getenv('GOOGLE_GEMINI_API_KEY', '').strip()
OPENAI_API_KEY = os.getenv('OPENAI_API_KEY', '').strip()
GEMINI_MODEL = os.getenv('GOOGLE_GEMINI_MODEL', 'gemini-1.5-pro')
GEMINI_TIMEOUT = int(os.getenv('GOOGLE_GEMINI_TIMEOUT', '15'))
OPENAI_TIMEOUT = int(os.getenv('OPENAI_TIMEOUT', '15'))


def generate_openai_summary(title: str, author: str, description: str) -> str:
    if not OPENAI_API_KEY:
        return ''

    prompt_text = (
        f'Write a short, engaging overview for the book titled "{title}"'
        + (f' by {author}' if author else '')
        + (f'. Use this description as context: {description}' if description else '')
        + ' Keep it under 120 words.'
    )

    request_url = 'https://api.openai.com/v1/chat/completions'
    headers = {
        'Content-Type': 'application/json',
        'Authorization': f'Bearer {OPENAI_API_KEY}',
    }
    payload = {
        'model': 'gpt-3.5-turbo',
        'messages': [
            {'role': 'system', 'content': 'You are a helpful book summary assistant.'},
            {'role': 'user', 'content': prompt_text},
        ],
        'max_tokens': 220,
        'temperature': 0.7,
    }

    request = urllib.request.Request(
        request_url,
        data=json.dumps(payload).encode('utf-8'),
        headers=headers,
        method='POST',
    )

    try:
        with urllib.request.urlopen(request, timeout=OPENAI_TIMEOUT) as response:
            result = json.loads(response.read().decode('utf-8'))
            choices = result.get('choices', [])
            if choices and choices[0].get('message'):
                return choices[0]['message'].get('content', '').strip()
    except urllib.error.HTTPError as e:
        logger.error(f'OpenAI API HTTP Error: {e.code} - {e.read().decode()}')
        return ''
    except urllib.error.URLError as e:
        logger.error(f'OpenAI API URL Error: {e.reason}')
        return ''
    except json.JSONDecodeError as e:
        logger.error(f'OpenAI API JSON Error: {e}')
        return ''
    except Exception as e:
        logger.error(f'OpenAI API Unexpected Error: {type(e).__name__}: {e}')
        return ''
    return ''


def generate_gemini_summary(title: str, author: str, description: str) -> str:
    if not GEMINI_API_KEY:
        return ''

    prompt = [
        {
            'role': 'system',
            'content': 'You are a helpful book summary assistant.'
        },
        {
            'role': 'user',
            'content': (
                f'Write a concise, engaging overview for the book titled "{title}"'
                + (f' by {author}' if author else '')
                + (f'. Use this description as context: {description}' if description else '')
                + ' Focus on the main theme, tone, and reader appeal, and keep it under 120 words.'
            )
        }
    ]

    api_endpoint = f'https://gemini.googleapis.com/v1/models/{GEMINI_MODEL}:generate'
    headers = {
        'Content-Type': 'application/json',
    }

    request_url = api_endpoint
    if GEMINI_API_KEY.startswith('AIza'):
        request_url = f'{api_endpoint}?key={GEMINI_API_KEY}'
    else:
        headers['Authorization'] = f'Bearer {GEMINI_API_KEY}'

    payload = {
        'temperature': 0.55,
        'maxOutputTokens': 220,
        'candidateCount': 1,
        'prompt': {
            'messages': prompt,
        },
    }

    request = urllib.request.Request(
        request_url,
        data=json.dumps(payload).encode('utf-8'),
        headers=headers,
        method='POST',
    )

    try:
        with urllib.request.urlopen(request, timeout=GEMINI_TIMEOUT) as response:
            result = json.loads(response.read().decode('utf-8'))
            candidate = result.get('candidates', [{}])[0]
            return candidate.get('output', '').strip()
    except urllib.error.HTTPError as e:
        logger.error(f'Gemini API HTTP Error: {e.code} - {e.read().decode()}')
        return ''
    except urllib.error.URLError as e:
        logger.error(f'Gemini API URL Error: {e.reason}')
        return ''
    except json.JSONDecodeError as e:
        logger.error(f'Gemini API JSON Error: {e}')
        return ''
    except Exception as e:
        logger.error(f'Gemini API Unexpected Error: {type(e).__name__}: {e}')
        return ''


def generate_book_summary(title: str, author: str, description: str) -> str:
    summary = ''
    if GEMINI_API_KEY:
        summary = generate_gemini_summary(title, author, description)
    if not summary and OPENAI_API_KEY:
        summary = generate_openai_summary(title, author, description)
    return summary
