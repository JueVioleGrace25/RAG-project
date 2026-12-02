from google.genai.errors import APIError
from tenacity import retry, retry_if_exception, stop_after_attempt, wait_random_exponential

def api_retry(function):
    return retry(retry=retry_if_exception(lambda e: isinstance(e, APIError) and e.code in {429,500,502,503,504}), wait=wait_random_exponential(multiplier=2,min=1,max=60), stop=stop_after_attempt(5), reraise=True)(function)
